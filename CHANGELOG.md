# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Git repository initialization
- Governance-compliant project structure
- `.workspace/` directory for development artifacts
- `.gitignore` for Python projects
- `.gitattributes` for cross-platform consistency
- `pyproject.toml` for modern Python packaging
- `CONTRIBUTING.md` guidelines
- `CODE_OF_CONDUCT.md`
- `SECURITY.md` policy
- `CHANGELOG.md`

### Changed
- `DbHandler` converted from single file to package structure
  - `DbHandler/SqliteHandler.py` - SQLite operations
  - `DbHandler/MySQLHandler.py` - MySQL operations
  - `DbHandler/__init__.py` - Package exports

## [1.0.0] - 2024-01-01

### Added
- Initial release
- `DataHandler` class for timestamp formatting
- `DbHandler` class for database operations
- `FileHandler` class for file operations
- `Requester` class for HTTP requests
- `HtmlScraper` class for HTML scraping
