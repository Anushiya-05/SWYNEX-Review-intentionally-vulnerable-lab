# SWYNEX Task 3: Review intentionally vulnerable lab
Simulated authorized lab review using fictional (synthetic) data. No real systems were accessed.

## Files
- Input: `practice-data.csv` (24 events)
- Script: `review_config.py`
- Output: `defensive-findings.csv`
- Validation: `validation-results.csv`, `test-log.txt`

## Run
`python3 review_config.py > test-log.txt`

## Workflow
Select the 11 `configuration_change` events, assign a priority, add a defensive recommendation, run 3 tests.

## Priority rules (my assumption)
- P1: high severity and not denied
- P2: high severity and denied, or medium severity
- P3: low severity

## Limitations
- The data has no actual configuration settings, so no specific vulnerability can be confirmed.
- `configuration_cha...` (cut off in the source preview) is taken as `configuration_change`.
- The input CSV was transcribed from a screenshot.
- T02 and T03 use synthetic test rows.
