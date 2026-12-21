# GETV-PROFILE-VALIDATION-FAILED: Profile missing required schema keys

## Error DSL

```log-error-dsl
{"category":"CONTRACT","causes":["One or more required environment variables declared by the profile schema or AppDefaults are missing.","A profile was edited externally without setting required keys before validation."],"code":"GETV-PROFILE-VALIDATION-FAILED","doNot":["Do not log values of already-present sensitive variables alongside missing key names.","Do not bypass schema validation in automated deployment scripts."],"meaning":"ProfileManager validation raised ProfileValidationError because required keys are missing in <category>/<name>.","owner":"service:getv","relatedEventTypes":["validation_failed","error_raised"],"remediation":["Set every missing key listed by ProfileValidationError.missing via getv set <category> <profile> KEY=VALUE.","Re-run schema validation against GETV_HOME after updating the profile."],"schema":"wellmanifest.logs/error/v1","severity":"ERROR","title":"Profile missing required schema keys","verification":["Run python3 -m pytest tests/ -k profile -v and verify profile validation passes."],"version":1}
```

## Situation

`ProfileManager` raises `ProfileValidationError(category, name, missing)` when validating required variables — [source](../../getv/profile.py).

## Meaning

The profile `<category>/<name>` is missing one or more required keys defined by its validation contract.

## Safe resolution

1. Inspect only the key names reported in `missing` (never log existing values).
2. Populate required keys with `getv set <category> <name> KEY=...`.

## Verification

- Re-running validation or `python3 -m pytest tests/ -v` passes with `0` failures.

## Do not

- Do not print secret values from surrounding profile entries.

## Related events

`validation_failed`, `error_raised`
