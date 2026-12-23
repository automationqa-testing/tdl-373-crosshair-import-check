# tdl-373-crosshair-import-check

Test repo for TDL-373 (crosshair reported 100% Execution Path Integrity when it could not import the code).

| Branch | Module | Expected crosshair.json |
| --- | --- | --- |
| `import-fail` | `app/missing.py` imports `notapkg_t172` (not installed) | `skipped: true`, reason `target_import_failed`, detail names `notapkg_t172` |
| `clean-import` | `app/clean.py` imports only `json` | `skipped: false`, `examples_generated` greater than 0 |
| `no-functions` | `app/constants.py` has no functions | `skipped: true`, reason `crosshair_error` (exit 2, no functions found) |
