# Changelog

This changelog starts on 2026-11-07. Previous notebook history remains in Git
history.

## [Unreleased]

### Changed

- Moved owner assignment and merged remote branch cleanup from GitHub Actions to local commands.

### Fixed

- Corrected the fraud detection notebook directory and documented its local CSV and kernel requirements.

- CTR and fraud examples now compute ROC AUC and average precision from continuous scores. Both random forest sections reuse `rf`. Keep the same train/test split, rerun the evaluation helper, then run each model’s training, prediction and reporting cells in notebook order, including resampling before the second forest. Recompute older rankings from continuous scores before comparing them.
- The prep moving average now requires a positive window size and returns only complete windows.

### Added

- Added merged same-repository branch cleanup with pre-delete branch checks, an explicit SHA lease, and 22 regression tests.

### Documentation

- Added English contribution guidelines, issue and PR templates, and automatic owner assignment for new issues and same-repository PRs. Added a root README with usage and verification steps.
- Added repository guidance, a notebook architecture overview, and a changelog
  entry point.
