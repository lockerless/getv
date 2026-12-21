# Operational Errors — getv

Look up the exception or diagnostic condition raised by `getv` (`getv/profile.py`, `getv/security.py`) and open the matching runbook below.
[Catalog manifest](catalog.v1.json) binds each condition to a stable WellManifest Logs diagnostic ID (`wellmanifest/logs` S3).

| Package message / failure | Runbook | Meaning |
| --- | --- | --- |
| `ImportError: Install getv[crypto] for encryption: pip install getv[crypto]` (`getv/security.py`) | [`GETV-CRYPTO-DEPENDENCY-MISSING`](runbooks/GETV-CRYPTO-DEPENDENCY-MISSING.md) | Optional `cryptography` dependency is not installed in the active environment |
| `cryptography.fernet.InvalidToken` / `ValueError` in `Fernet(key)` (`getv/security.py`) | [`GETV-ENCRYPTION-KEY-INVALID`](runbooks/GETV-ENCRYPTION-KEY-INVALID.md) | Invalid Fernet key format, key mismatch, or tampered ciphertext during encrypt/decrypt |
| `FileNotFoundError: Source profile not found: <category>/<name>` (`getv/profile.py`) | [`GETV-PROFILE-NOT-FOUND`](runbooks/GETV-PROFILE-NOT-FOUND.md) | Requested source profile file does not exist under `GETV_HOME` |
| `ProfileValidationError` (`getv/profile.py`) | [`GETV-PROFILE-VALIDATION-FAILED`](runbooks/GETV-PROFILE-VALIDATION-FAILED.md) | Required keys or schema constraints are missing in a validated profile |

## Privacy & Secret Handling

Never include plaintext `.env` values, Fernet encryption keys, API tokens, or decrypted passwords in bug reports, logs, or tickets.
Attach only the CLI subcommand, category/profile name, sanitized `GETV_HOME` path, and error code.

## Catalog Verification

Set `LOGS_ROOT` to your local `wellmanifest/logs` checkout:

```sh
python3 -B "$LOGS_ROOT/standard/logs_check.py" error-adoption --root "$LOGS_ROOT" --catalog "$PWD/errors/catalog.v1.json" --format json
```
