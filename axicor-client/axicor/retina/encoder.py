import math
import numpy as np
import cv2

class RetinaEncoder:
    """
    [DOD] Event-Driven Vision Pipeline.
    Converts RGB frames into sparse feature bitmasks (DoG, Motion, Color) 
    without any heap allocations.
    """
    def __init__(self, width: int, height: int, batch_size: int, 
                 center_sigma: float = 1.0, surround_sigma: float = 2.0, base_threshold: float = 15.0):
        self.W = width
        self.H = height
        self.N = width * height
        self.B = batch_size

        self.center_sigma = center_sigma
        self.surround_sigma = surround_sigma
        self.base_threshold = base_threshold

        # C-ABI Warp Alignment (strictly multiple of 32 bits for each tick)
        self.padded_N = math.ceil(self.N / 64) * 64
        self.bytes_per_tick = self.padded_N // 8
        self.total_bytes = self.bytes_per_tick * self.B

        # [DOD] Pre-allocated buffers (Zero-Garbage)
        self._frame_f32 = np.zeros((self.H, self.W, 3), dtype=np.float32)
        self._gray = np.zeros((self.H, self.W), dtype=np.float32)
        self._prev_gray = np.zeros((self.H, self.W), dtype=np.float32)
        self._center = np.zeros((self.H, self.W), dtype=np.float32)
        self._surround = np.zeros((self.H, self.W), dtype=np.float32)
        self._dog = np.zeros((self.H, self.W), dtype=np.float32)
        self._motion = np.zeros((self.H, self.W), dtype=np.float32)

        self._b = np.zeros((self.H, self.W), dtype=np.float32)
        self._g = np.zeros((self.H, self.W), dtype=np.float32)
        self._r = np.zeros((self.H, self.W), dtype=np.float32)
        self._rg_opp = np.zeros((self.H, self.W), dtype=np.float32)
        self._by_opp = np.zeros((self.H, self.W), dtype=np.float32)
        self._yellow = np.zeros((self.H, self.W), dtype=np.float32)

        self._bool_buffer = np.zeros(self.padded_N, dtype=np.bool_)
        self._batch_bool_buffer = np.zeros((self.B, self.padded_N), dtype=np.bool_)
        self._packed_buffer = np.zeros((self.B, self.bytes_per_tick), dtype=np.uint8)
        self._powers = np.array([1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)
        self._bits_view = self._batch_bool_buffer.view(np.uint8).reshape(self.B, self.bytes_per_tick, 8)

    def encode_into(self, frame_bgr: np.ndarray, tx_view: memoryview) -> int:
        if frame_bgr.shape[:2] != (self.H, self.W):
            raise ValueError(f"Fovea size mismatch: expected {(self.H, self.W)}, got {frame_bgr.shape[:2]}")

        # 0. Zero-allocation type cast (uint8 -> float32)
        self._frame_f32[:] = frame_bgr
        self._batch_bool_buffer.fill(False) # Default to biological silence

        # 1. Grayscale & Mean-Based Inhibition (Dynamic Threshold)
        cv2.cvtColor(self._frame_f32, cv2.COLOR_BGR2GRAY, dst=self._gray)
        mean_illum = cv2.mean(self._gray)[0]
        dynamic_thresh = self.base_threshold + (mean_illum * 0.1)

        # --- TICK 0: Difference of Gaussians (Contours) ---
        cv2.GaussianBlur(self._gray, (0, 0), self.center_sigma, dst=self._center)
        cv2.GaussianBlur(self._gray, (0, 0), self.surround_sigma, dst=self._surround)
        np.subtract(self._center, self._surround, out=self._dog)
        np.greater(self._dog.ravel(), dynamic_thresh, out=self._bool_buffer[:self.N])
        self._batch_bool_buffer[0, :] = self._bool_buffer

        # --- TICK 1: Frame Delta (Motion) ---
        cv2.absdiff(self._gray, self._prev_gray, dst=self._motion)
        np.greater(self._motion.ravel(), dynamic_thresh, out=self._bool_buffer[:self.N])
        self._batch_bool_buffer[1, :] = self._bool_buffer
        np.copyto(self._prev_gray, self._gray)

        # --- TICK 2 & 3: Chromatic Opponents ---
        # Fast in-place extraction of BGR channels (0=B, 1=G, 2=R)
        cv2.extractChannel(self._frame_f32, 0, dst=self._b)
        cv2.extractChannel(self._frame_f32, 1, dst=self._g)
        cv2.extractChannel(self._frame_f32, 2, dst=self._r)

        # Tick 2: R-G (Red-Green)
        np.subtract(self._r, self._g, out=self._rg_opp)
        np.greater(self._rg_opp.ravel(), dynamic_thresh, out=self._bool_buffer[:self.N])
        self._batch_bool_buffer[2, :] = self._bool_buffer

        # Tick 3: B-Y (Blue-Yellow) -> Y = (R+G)/2
        np.add(self._r, self._g, out=self._yellow)
        np.multiply(self._yellow, 0.5, out=self._yellow)
        np.subtract(self._b, self._yellow, out=self._by_opp)
        np.greater(self._by_opp.ravel(), dynamic_thresh, out=self._bool_buffer[:self.N])
        self._batch_bool_buffer[3, :] = self._bool_buffer

        # 4. Strict C-ABI Packing (Little-Endian)
        np.dot(self._bits_view, self._powers, out=self._packed_buffer)
        tx_view[:self.total_bytes] = self._packed_buffer.ravel()

        return self.total_bytes
