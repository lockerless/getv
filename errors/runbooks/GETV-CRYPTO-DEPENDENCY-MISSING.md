# GETV-CRYPTO-DEPENDENCY-MISSING: Optional cryptography dependency not installed

## Error DSL

```log-error-dsl
{"category":"DEPENDENCY","causes":["The cryptography package required for Fernet encryption/decryption is not installed.","getv was installed without the [crypto] or [all] extra."],"code":"GETV-CRYPTO-DEPENDENCY-MISSING","doNot":["Do not commit plaintext secrets when encryption fails.","Do not vendor cryptographic primitives outside cryptography.fernet."],"meaning":"encrypt_value, decrypt_value, or generate_key raised ImportError because cryptography is unavailable.","owner":"service:getv","relatedEventTypes":["error_raised"],"remediation":["Install encryption support via pip install 'getv[crypto]' or pip install 'getv[all]'.","Verify cryptography imports cleanly in the target Python virtualenv before re-running."],"schema":"wellmanifest.logs/error/v1","severity":"ERROR","title":"Optional cryptography dependency not installed","verification":["Run python3 -m pytest tests/test_security.py -v and verify all security tests pass."],"version":1}
```

## Situation

`encrypt_value`, `decrypt_value`, or `generate_key` raises `ImportError("Install getv[crypto] for encryption: pip install getv[crypto]")` — [source](../../getv/security.py).

## Meaning

`getv/security.py` could not import `cryptography.fernet.Fernet`.

- Only base `getv` dependencies (`python-dotenv`, `click`) are installed in the active environment.

## Safe resolution

1. Install the `[crypto]` extra (`pip install 'getv[crypto]'` or `pip install 'getv[all]'`).
2. Re-run `python3 -m pytest tests/test_security.py`.

## Verification

- `python3 -c "from cryptography.fernet import Fernet; print('OK')"` exits `0`.

## Do not

- Do not downgrade sensitive values to plaintext storage as a workaround.

## Related events

`error_raised`
