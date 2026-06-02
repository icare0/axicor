## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2026-06-02 - NumPy bit-packing performance bottleneck
**Learning:** In NumPy, combining `np.multiply` with `np.sum` to perform manual bit-packing introduces memory overhead by allocating an intermediate 3D array (`_mul_temp`), significantly increasing GC pressure during high-throughput I/O.
**Action:** Replace `np.multiply` and `np.sum` with a single `np.dot(bits_view, powers, out=packed_buffer)` call to perform zero-allocation bit-packing and reduce execution time per batch.
