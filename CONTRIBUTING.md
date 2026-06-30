# Contributing to Second Brain AI

Thank you for your interest in contributing to Second Brain AI! This document provides guidelines and instructions for contributing to this project.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contributing Guidelines](#contributing-guidelines)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Documentation](#documentation)

## Code of Conduct

This project adheres to a Code of Conduct. By participating, you are expected to:

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Accept responsibility and apologize for mistakes

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://code.swecha.org/Pooja_kumawat/second-brain-ai.git`
3. Create a feature branch: `git checkout -b feature/my-new-feature`
4. Make your changes
5. Test your changes
6. Commit your changes: `git commit -m "feat: add new feature"`
7. Push to your fork: `git push origin feature/my-new-feature`
8. Open a Pull Request

## Development Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- Git

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env

# Edit .env with your configuration

# Run development server
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

## Contributing Guidelines

### Types of Contributions

We welcome several types of contributions:

- 🐛 Bug fixes
- ✨ New features
- 📝 Documentation improvements
- 🎨 UI/UX enhancements
- 🧪 Test coverage improvements
- 🔧 Tooling and infrastructure

### Before Contributing

- Check existing issues and pull requests to avoid duplicates
- For major changes, open an issue first to discuss the proposed change
- Ensure your code follows the project's coding standards

## Pull Request Process

1. **Update Documentation**: Ensure README.md and other docs are updated if needed
2. **Add Tests**: Include tests for new features or bug fixes
3. **Follow Coding Standards**: Adhere to the project's style guidelines
4. **Commit Messages**: Use conventional commit format:
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation changes
   - `style:` for formatting changes
   - `refactor:` for code refactoring
   - `test:` for adding tests
   - `chore:` for maintenance tasks

5. **PR Description**: Provide a clear description of:
   - What the PR does
   - Why it's needed
   - How it was tested
   - Any breaking changes

6. **Review Process**: Maintainers will review your PR and may request changes

## Coding Standards

### Python (Backend)

- Follow PEP 8 style guide
- Use type hints for function parameters and return values
- Write docstrings for all functions, classes, and modules
- Maximum line length: 100 characters
- Use meaningful variable and function names

Example:
```python
def process_document(file_path: str) -> dict:
    """
    Process a document and extract structured data.
    
    Args:
        file_path: Path to the document file
        
    Returns:
        Dictionary containing extracted data
    """
    pass
```

### TypeScript/React (Frontend)

- Use TypeScript for all new code
- Follow React best practices and hooks patterns
- Use functional components with hooks
- Write clear component and function names
- Add JSDoc comments for complex functions

Example:
```typescript
interface UserProps {
  userId: number;
  username: string;
}

export function UserProfile({ userId, username }: UserProps) {
  // Component logic
}
```

## Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Frontend Tests

```bash
cd frontend
npm test
```

### Test Requirements

- Write tests for all new features
- Ensure all existing tests pass
- Aim for good test coverage
- Test edge cases and error conditions

## Documentation

### Required Documentation

When adding new features, update:

1. **README.md** - Update feature list if applicable
2. **AUTHENTICATION.md** - If changing auth flow
3. **Inline comments** - For complex logic
4. **API documentation** - Update FastAPI docstrings

### Documentation Standards

- Use clear, concise language
- Include code examples where helpful
- Keep documentation up-to-date with code changes
- Use proper markdown formatting

## Issue Reporting

When reporting issues, please include:

1. **Description**: Clear description of the issue
2. **Steps to Reproduce**: Step-by-step instructions
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**: OS, Python version, Node version
6. **Screenshots**: If applicable
7. **Additional Context**: Any other relevant information

## Feature Requests

For feature requests, please provide:

1. **Problem Statement**: What problem does this solve?
2. **Proposed Solution**: How should it work?
3. **Alternatives**: Other solutions you've considered
4. **Use Cases**: Who would benefit from this feature?

## Questions?

If you have questions or need help:

- Open an issue with the `question` label
- Check existing documentation
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the GNU Affero General Public License v3.0 (AGPL-3.0).

---

Thank you for contributing to Second Brain AI! 🚀