# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

*

### Changed

*

### Fixed

*

## [0.8.0] - 2026-12-22

### Changed

* Line endings of the files normalized to LF
* Scripts write LF line endings by default, keeping CRLF only for the native Windows files
* Python release candidate removed from the continuous integration pipeline
* Latest version of the checkout action in the CI workflows
* Python 3.13, 3.14 and 3.15 in the continuous integration pipeline
* Releases built on Python 3.15
* Titles in the steps of the CI workflows

### Fixed

* Newline setting of the encoding configurations being ignored
* Newline and rule options rejected by the encoding and stylesheets command lines
* Joined files mixing the line endings of the files they join

## [0.7.1] - 2026-03-12

### Added

* `__main__.py` entry point to allow running the package with `python -m admin_scripts`

## [0.7.0] - 2026-01-08

### Added

* AGENTS.md file with comprehensive contribution guidelines and coding standards
* CHANGELOG.md file for tracking project changes
* CLAUDE.md file for AI assistant guidance

### Changed

* Package name from "admin_scripts" to "admin-scripts" for consistency
* CI workflow upgraded from Python 2.7 to Python 3.12
* Added pytest as the test runner in CI workflow
* Added setuptools upgrade step in CI workflow
