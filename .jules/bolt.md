## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2026-05-27 - Python Zero-Malloc Bit Packing
**Learning:** In NumPy, built-in functions like `np.packbits` that do not support an `out=` parameter will always allocate a temporary array on the heap, even if the result is assigned to a slice (`buffer[:] = np.packbits(...)`). In environments enforcing strict Zero-GC or Zero-Malloc constraints (like the Axicor I/O pipeline hot-loop), replacing manual boolean scaling (using `np.multiply` and `np.sum` with `out=` buffers) with `np.packbits` introduces a critical architectural regression by re-introducing GC allocations.
**Action:** When optimizing hot loops with explicit Zero-GC constraints, prioritize zero-allocation patterns over raw CPU throughput. If a NumPy function lacks an `out=` parameter, avoid it. Validate constraint compliance directly using `gc.get_count()` tests before assuming slice assignment is safe.
