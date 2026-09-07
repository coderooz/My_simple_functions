# Project Reference Index (PRI)

**Project:** custom_functions (My_simple_functions)
**Version:** 1.0.0
**Last Updated:** 2026-09-07
**Status:** Active

---

## Project Identity

| Field | Value |
|-------|-------|
| Name | custom_functions |
| Package Name | custom-functions |
| Language | Python 3.12+ |
| Type | Library (PyPI package) |
| License | MIT |
| Author | Ranit Saha (@coderooz) |
| Repository | https://github.com/coderooz/My_simple_functions |

---

## Directory Structure

```
custom_functions/
├── .github/                    # GitHub configuration
│   ├── CODEOWNERS              # Code ownership
│   ├── dependabot.yml          # Dependency updates
│   ├── ISSUE_TEMPLATE/         # Issue templates
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── question.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/              # CI/CD pipelines
│       ├── build.yml
│       ├── lint.yml
│       └── test.yml
├── .opencode/                  # OpenCode configuration
│   └── reference/
│       └── PROJECT_REFERENCE_INDEX.md  # This file
├── .workspace/                 # Development artifacts (governance)
├── DbHandler/                  # Database handlers package
│   ├── __init__.py
│   ├── MySQLHandler.py         # MySQL operations
│   └── SqliteHandler.py        # SQLite operations
├── DataHandlers.py             # Data manipulation utilities
├── FileHandler.py              # File I/O operations
├── HtmlScraper.py              # HTML scraping
├── Requester.py                # HTTP requests
├── __init__.py                 # Package root
├── setup.py                    # Legacy setup
├── pyproject.toml              # Modern Python config
├── requirement.txt             # Dependencies
├── Readme.md                   # Documentation
├── LICENSE                     # MIT License
├── CHANGELOG.md                # Version history
├── CONTRIBUTING.md             # Contribution guide
├── CODE_OF_CONDUCT.md          # Community guidelines
├── SECURITY.md                 # Security policy
├── .gitignore                  # Git ignore rules
├── .gitattributes              # Git attributes
└── .editorconfig               # Editor config
```

---

## Module Reference

### DataHandlers.py

| Class/Function | Description |
|----------------|-------------|
| `DataHandler` | Timestamp formatting and data manipulation utilities |
| `DataHandler.timestamp()` | Format datetime with timezone support |
| `valreplace()` | Replace values in lists/dicts |
| `equalizer_dict()` | Equalize dictionary structures |

### DbHandler/ (Package)

#### SqliteHandler.py

| Class | Description |
|-------|-------------|
| `SqliteHandler` | Full SQLite database management |
| `SqliteHandler.insert()` | Insert data into tables |
| `SqliteHandler.fetch()` | Query data with filtering |
| `SqliteHandler.createTb()` | Create tables |
| `SqliteHandler.update()` | Update records |
| `SqliteHandler.json_insert()` | Insert from JSON data |
| `SqliteHandler.csv_insert()` | Insert from CSV files |
| `SqliteHandler.export_data()` | Export to JSON/CSV |

#### MySQLHandler.py

| Class | Description |
|-------|-------------|
| `MySqlHandler` | MySQL database operations |
| `MySqlHandler.createTb()` | Create MySQL tables |
| `MySqlHandler.connect_db()` | Connect to databases |
| `MySqlHandler.execute()` | Execute MySQL queries |

### FileHandler.py

| Method | Description |
|--------|-------------|
| `FileHandler.read()` | Read file contents |
| `FileHandler.write()` | Append to file |
| `FileHandler.write_over()` | Overwrite file |
| `FileHandler.getFiles()` | List directory contents |
| `FileHandler.read_csv()` | Read CSV files |
| `FileHandler.write_csv()` | Write CSV files |
| `FileHandler.read_excel()` | Read Excel files |
| `FileHandler.write_excel()` | Write Excel files |
| `FileHandler.read_pdf()` | Extract PDF text |

### Requester.py

| Class | Description |
|-------|-------------|
| `Requester` | HTTP request handling |
| `Requester.get()` | GET requests |
| `Requester.post()` | POST requests |

### HtmlScraper.py

| Class | Description |
|-------|-------------|
| `HtmlScraper` | HTML parsing and scraping |

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pytz | >=2023.3.0 | Timezone handling |
| requests | >=2.31.0 | HTTP requests |
| db-sqlite3 | >=0.0.1 | SQLite support |
| pandas | >=2.1.3 | Data manipulation |
| mysql-connector-python | >=2.2.9 | MySQL connectivity |
| openpyxl | >=3.1.2 | Excel file support |
| PyPDF2 | >=3.0.0 | PDF processing |

---

## Development Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pytest | >=7.0.0 | Testing framework |
| pytest-cov | >=4.0.0 | Coverage reporting |
| black | >=23.0.0 | Code formatting |
| isort | >=5.0.0 | Import sorting |
| flake8 | >=6.0.0 | Linting |
| mypy | >=1.0.0 | Type checking |
| twine | >=4.0.0 | Package publishing |

---

## CI/CD Workflows

| Workflow | Trigger | Purpose |
|----------|---------|---------|
| lint.yml | push/PR to main | Code quality checks |
| test.yml | push/PR to main | Run test suite |
| build.yml | push/PR to main | Build and verify package |

---

## Governance Compliance

| Requirement | Status |
|-------------|--------|
| `.workspace/` directory | ✅ Present |
| `.gitignore` | ✅ Present |
| `.gitattributes` | ✅ Present |
| `.editorconfig` | ✅ Present |
| LICENSE | ✅ MIT |
| CONTRIBUTING.md | ✅ Present |
| CODE_OF_CONDUCT.md | ✅ Present |
| SECURITY.md | ✅ Present |
| CHANGELOG.md | ✅ Present |
| CI/CD workflows | ✅ Present |
| Issue templates | ✅ Present |
| PR template | ✅ Present |
| CODEOWNERS | ✅ Present |
| Dependabot | ✅ Present |
| PRI (this file) | ✅ Present |

---

## Notes

- `DbHandler` is a package (directory) in local project, not a single file as in GitHub upload
- `requirement.txt` is kept for backward compatibility; prefer `pyproject.toml`
- `.workspace/` contains development artifacts and is gitignored
- All governance requirements are satisfied

---

## Revision History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-09-07 | Initial PRI creation |
