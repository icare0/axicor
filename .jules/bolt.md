## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2026-04-24 - Numpy Zero-GC bitpacking bottleneck
**Learning:** While manually bit-packing with `np.multiply(A, B)` followed by `np.sum(axis)` avoids Python-level garbage collection, it still forces NumPy to allocate an intermediate 3D array in C memory, consuming unnecessary memory bandwidth.
**Action:** Use `np.dot(A, B, out=target)` instead. It achieves true Zero-GC (zero intermediate mallocs in C) and is significantly faster since it computes the sum-product in a single pass without materialized intermediates.
