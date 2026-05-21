## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2024-05-18 - Python Numpy Packbits Optimization
**Learning:** Manual boolean array packing (via `np.multiply` on bit powers and `np.sum(axis=2)`) is an anti-pattern in high-performance loop logic, even if done to achieve strictly zero allocations. Numpy's built-in `np.packbits(..., axis=1, bitorder='little')` executes ~20x faster because it leverages optimized C bitwise routines.
**Action:** Always prefer `np.packbits` for bool-to-uint8 conversion. To minimize garbage collection (GC) overhead and adhere to zero-malloc architecture goals, assign the output of `np.packbits` directly into a pre-allocated memory slice (e.g., `preallocated_buffer[:] = np.packbits(...)`). Although this creates a tiny, short-lived temporary array internally, the massive performance gain outweighs the trivial GC cost.
