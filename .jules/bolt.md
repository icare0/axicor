## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2024-11-20 - Numpy packbits performance vs zero-allocation
**Learning:** Manual bit-packing using array multiplication and summation in Python is ~20x slower than `np.packbits`. While `np.packbits` allocates a temporary array (since it lacks an `out=` parameter), using slice assignment into a pre-allocated buffer (`_packed_buffer[:] = np.packbits(...)`) ensures that any downstream `memoryview` bounds to that buffer remain valid for zero-copy transmission. The minor garbage collection overhead is a worthwhile tradeoff for the massive throughput gain.
**Action:** Always favor Numpy's C-accelerated `np.packbits` over manual array multiplication for packing bits. Use slice assignment to maintain downstream buffer views, acknowledging the minor temporary allocation.
