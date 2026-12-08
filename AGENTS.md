# hands-on-2025 repository guide

This repository is a collection of hands-on notebooks for data-science and
machine-learning practice. Keep notebooks reproducible, leave source datasets
and credentials out of Git, and record assumptions in the notebook or its
nearby README.

## Working conventions

- Start with the notebook's existing cells and preserve the learning sequence.
- Keep generated exports, credentials, and local environment files untracked.
- When changing a notebook, inspect the notebook JSON and run the affected
  cells when the required local data and packages are available.
- Use `git diff --check` before delivery; there is no repository-wide build
  command.

## Documentation

- [Architecture](ARCHITECTURE.md) describes the notebook groups and their
  input/output boundaries.
- [Changelog](CHANGELOG.md) records documentation and material changes.
- Update the architecture when the notebook taxonomy or data boundary changes.

## GitHub issue tracking

- Before creating a working branch for a bug fix or feature, confirm the original GitHub issue and its acceptance criteria. Reuse an existing issue for the same work. If needed, open one with context, expected behavior, and verification steps.
- Reference the original issue in the PR. Use `Closes #123` only if merging into the default branch satisfies all acceptance criteria. Use a plain issue link for a PR to a release branch, partial work, or work awaiting a release, deployment, or acceptance check.
- After merge, verify the original criteria and record the PR and any required release, deployment, or acceptance evidence on the issue. Once all criteria pass, close the issue as `completed` if it is still open. Read back the GitHub state and closure reason even when GitHub closes it automatically. Keep incomplete issues open and record the next step.
