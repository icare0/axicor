## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2026-05-30 - [np.packbits allocation and temporary arrays in Numpy C-Backend]
**Learning:** `np.packbits` and manual bitpacking using `np.multiply` + `np.sum` cause temporary array allocations and performance bottlenecks in the Hot Loop.
**Action:** Always use `np.dot(bits_view, powers, out=packed_buffer)` for manual bitpacking to avoid hidden heap allocations and achieve zero-GC execution in hot paths.
