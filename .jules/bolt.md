## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).
## 2024-11-09 - Zero-GC Bit Packing
**Learning:** In highly constrained, zero-allocation Python codebases (like Axicor client encoders), replacing multi-step Numpy routines like `np.multiply(..., out=temp)` followed by `np.sum(temp, out=packed)` with a single `np.dot` removes the need for temporary 3D array buffers completely.
**Action:** Use `np.dot` with `out=` when doing element-wise scaling and summation across axes in Python hot-loops to eliminate `np.zeros` allocations entirely and avoid high memory bandwidth overhead.
