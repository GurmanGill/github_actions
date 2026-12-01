# Contribution Guidelines

## Development Process

1. Create a feature branch from main.
2. Implement the required changes.
3. Execute linting and formatting checks.
4. Execute relevant automated tests.
5. Commit and push the changes.
6. Create a pull request targeting main.
7. Resolve reviewer feedback.
8. Wait for required CI checks to pass.
9. Obtain required approvals.
10. Merge using squash merge.

## Branch Naming

- feature/description
- bugfix/description
- hotfix/description
- docs/description

## Code Quality

Execute the following commands before creating a PR:

    ruff check src/ tests/
    ruff format --check src/ tests/
    python -m pytest tests/ --cov=src

## Coverage

Relevant application components must maintain at least
80% coverage.

## Security

Never commit credentials, access tokens, passwords,
private keys or environment-specific secrets.

## Pull Requests

Complete the pull request template and resolve all
required review conversations before merging.