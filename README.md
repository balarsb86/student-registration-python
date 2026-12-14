# Student Registration (Python)

CI/CD practice project. 2 code files, 2 test files, 26 tests.

| File | Job |
|---|---|
| validators.py | Checks name, email and age |
| registry.py | Registers, finds and removes students; no duplicate emails |
| test_validators.py, test_registry.py | The tests |

## Run locally

    python -m venv venv
    source venv/bin/activate        (Git Bash on Windows: source venv/Scripts/activate)
    pip install -r requirements.txt
    flake8 --exclude=venv .
    pytest -v --cov=validators --cov=registry --cov-fail-under=80

## Changes to the pipeline (compared with the calculator)

- Test step: `pytest -v --cov=validators --cov=registry --cov-fail-under=80`
- Build job: `cp validators.py registry.py dist/`
- No Docker job yet. Use `needs: build` for deploy-staging and release.

## Break-it labs

| Change | Fails at |
|---|---|
| Add an unused import to registry.py | Lint |
| Change `16 <= age` to `18 <= age` in validators.py | Test |
| Delete test_registry.py | Test (coverage under 80%) |
| Remove the duplicate-email check in `register` | Test |

## Homework

1. Add a phone number field with `validate_phone` and tests.
2. Limit the registry to 3 students, with a test.
3. Reject names longer than 40 characters.
