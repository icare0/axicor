## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).
## 2024-05-18 - C-Backed Bitpacking Speedup in Python Encoders
**Learning:** Manual bit-packing using `np.multiply` with shifted arrays and `np.sum` in python loops generates persistent garbage and executes extremely slowly (~40x slower than native methods).
**Action:** Use `np.packbits(bool_array, axis=1, bitorder='little')` directly. Assign the result to a pre-allocated array slice (`self._packed_buffer[:] = ...`) to prevent long-lived allocations and strictly conform to Zero-Malloc real-time requirements.

## 2024-05-18 - Axicor Client Array Mapping
**Learning:** `np.reshape` does NOT transpose multi-dimensional axes, it strictly re-strides 1D byte strings. For data originally structured as `(Batch, Variables, Neurons)` in memory, the decoder MUST parse it as `(Variables, Neurons, Batch)` before using summation axes.
**Action:** Never change reshape tuple structures in the decoder to "match" the memory layout tuple - it will corrupt the data integration pipeline.
