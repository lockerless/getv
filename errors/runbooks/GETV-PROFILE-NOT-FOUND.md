# GETV-PROFILE-NOT-FOUND: Requested profile does not exist under GETV_HOME

## Error DSL

```log-error-dsl
{"category":"CONFIGURATION","causes":["The requested category/profile .env file does not exist under GETV_HOME (~/.getv by default).","GETV_HOME points to a different directory than the one containing the target profile."],"code":"GETV-PROFILE-NOT-FOUND","doNot":["Do not print raw profile contents when listing categories or profiles.","Do not hardcode machine-specific home paths in committed examples or CI."],"meaning":"ProfileManager raised FileNotFoundError because the named category/profile path is absent.","owner":"service:getv","relatedEventTypes":["error_raised"],"remediation":["Verify GETV_HOME or pass --home pointing to the directory containing the category and profile.","Create or copy the source profile before running copy/read operations."],"schema":"wellmanifest.logs/error/v1","severity":"ERROR","title":"Requested profile does not exist under GETV_HOME","verification":["Run getv --home <dir> list and verify the expected category/profile is present."],"version":1}
```

## Situation

`ProfileManager.copy` or profile lookup raises `FileNotFoundError: Source profile not found: <category>/<name>` — [source](../../getv/profile.py).

## Meaning

No `.env` profile file exists for `<category>/<name>` under the active `GETV_HOME`.

- Typo in category or profile name, or `GETV_HOME` unset/different.

## Safe resolution

1. Check `GETV_HOME` (or pass `--home <dir>`).
2. Run `getv list <category>` to inspect existing profiles.
3. Initialize the profile first before copying or reading it.

## Verification

- `getv list <category>` lists the expected profile and the command exits `0`.

## Do not

- Do not expose unrelated user profile paths or secret values in diagnostics.

## Related events

`error_raised`
