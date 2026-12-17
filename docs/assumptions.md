# Input Assumptions

## Project Context
This is a fictional delivery-pipeline practice project using synthetic data supplied with the assignment.

## Input
- Source file: practice-data.csv
- Records: 24
- Fields: 5
- Encoding: CSV with a header row

## Field Definitions
| Field | Meaning | Handling |
|---|---|---|
| run_id | Synthetic run identifier | Preserve as text |
| stage | Fictional processing stage | Preserve supplied value |
| status | Fictional status | Preserve supplied value |
| duration_seconds | Duration in seconds | Preserve numeric value |
| version | Version label | Preserve as text |

## Assumptions
1. The supplied file is the authoritative original input.
2. The working copy must not overwrite the original.
3. Missing values must be reported, not silently replaced.
4. The assignment does not define allowed stage or status values; no unsupported restrictions will be imposed.
5. Additional negative test inputs will be clearly labeled synthetic.
6. Validation results must be supported by actual test output.

## Limitations
- The dataset is fictional and does not represent a production system.
- No real accounts or production infrastructure are used.
- Local Git release controls simulate a protected release path; they are not hosted-platform branch protection.
