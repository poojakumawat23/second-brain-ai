# Contributing to Second Brain AI

Thank you for your interest in contributing to **Second Brain AI**!

This project is an offline-first, CPU-optimized application that transforms unstructured documents into structured knowledge using local processing. We welcome contributions that improve functionality, performance, documentation, and code quality.

---

## Getting Started

### 1. Fork the Repository

Fork this repository and clone it to your local machine.

```bash
git clone <repository-url>
cd second-brain-ai
```

---

## Backend Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the backend:

```bash
uvicorn app.main:app --reload
```

---

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## Development Guidelines

* Keep the project **offline-first**.
* Do not introduce cloud AI APIs.
* Prefer CPU-friendly libraries.
* Follow the existing project structure.
* Write clear and maintainable code.
* Add comments where necessary.
* Test your changes before committing.

---

## Commit Messages

Use semantic commit messages.

Examples:

```
feat: add offline structured data extraction

fix: resolve PDF parser issue

docs: update README

refactor: improve chunking pipeline

test: add parser unit tests

chore: update dependencies
```

---

## Pull Requests

Before creating a pull request:

* Ensure the application runs successfully.
* Verify all tests pass.
* Update documentation if required.
* Keep pull requests focused on a single feature or fix.

---

## Reporting Issues

When opening an issue, include:

* Description
* Steps to reproduce
* Expected behavior
* Actual behavior
* Screenshots or logs (if applicable)

---

## Code Style

* Follow PEP 8 for Python.
* Use meaningful variable and function names.
* Avoid duplicate code.
* Keep functions modular and reusable.

---

## License

By contributing to this project, you agree that your contributions will be licensed under the project's GNU AGPL v3 License.
