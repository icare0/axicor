## 2025-02-18 - [Insecure Temporary File Path]
**Vulnerability:** IPC code (`axicor-core/src/ipc.rs`) used a predictable, hardcoded path in `/tmp/` for Unix domain sockets (`/tmp/axicor_baker_{:08X}.sock`).
**Learning:** Hardcoded `/tmp` paths are susceptible to symlink hijacking or DoS if a malicious user creates a file at that path first. Rust's `std::env::temp_dir()` respects environment variables like `TMPDIR` and is generally safer in restricted environments.
**Prevention:** Always use `std::env::temp_dir()` or a secure temp file library rather than hardcoding `/tmp` when generating paths for temporary resources or sockets.
