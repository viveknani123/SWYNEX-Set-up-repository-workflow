# SWYNEX Task 1 - Repository Workflow

## Project
Delivery Pipeline - Simulated Project

## Objective
Demonstrate a Git branching workflow, CSV input validation, validation evidence, and a controlled release path.

## Environment
- Ubuntu 24.04 on WSL
- Git 2.43.0
- Python 3.12.3
- Local practice repository

## Repository Branch Strategy
- main: stable release branch
- develop: integration branch
- feature/*: individual development work

Changes follow the documented review and validation process before release.

## Project Structure
- inputs/original/: Original assignment inputs
- data/working/: Separate working copy
- data/test-cases/: Synthetic negative test inputs
- data/output/: Validated output copy
- scripts/: Python validation script
- docs/: Assumptions and workflow diagram
- evidence/: Test execution logs

## Data Workflow
1. Preserve the original practice-data.csv.
2. Create a separate working copy.
3. Validate CSV headers, required fields, unique run IDs, and non-negative integer durations.
4. Save validation evidence.
5. Copy validated data to data/output/processed-data.csv.

No transformations are applied to the supplied records.

## Validation
Run the normal validation:

    python3 scripts/validate.py data/working/practice-data.csv

Run the empty-input test:

    python3 scripts/validate.py data/test-cases/empty-input.csv

Run the constraint-violation test:

    python3 scripts/validate.py data/test-cases/invalid-duration.csv

Results are documented in validation-template.csv.
Execution logs are stored in evidence/.

## Assumptions
See docs/assumptions.md.

## Workflow Diagram
See docs/workflow-diagram.md.

## Limitations
- All supplied practice data is fictional.
- Negative test inputs are synthetic and separately identified.
- No production infrastructure or real accounts are used.
- The local workflow documents review and release gates. It is not equivalent to hosted-platform branch protection.
- Validation rules are limited to documented assumptions.

## Current Status
Repository setup, input preservation, CSV validation, three test scenarios, evidence collection, and workflow documentation completed.

## Protected Release Path

- A local bare Git repository is used as the remote.

- A server-side pre-receive hook protects the main branch.

- Direct single-parent commits to main are rejected.

- Release merge commits are allowed.

- A direct-push rejection test was executed and recorded.

- Evidence: evidence/release-protection-test.txt

- This is a local simulation, not GitHub branch protection.
