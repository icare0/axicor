## 2024-05-30 - [Fix Predictable temp paths]
**Vulnerability:** Predictable `/tmp/axicor_baker_{:08X}.sock` paths created via format string instead of secure tempfile generation
**Learning:** `std::env::temp_dir()` alone is not secure on Linux because it defaults to `/tmp`, which is a shared directory subject to symlink squatting and predictable path generation vulnerabilities without the use of `tempfile`.
**Prevention:** Always use the `tempfile` crate for secure path creation, or restrict access correctly when dealing with shared folders.
