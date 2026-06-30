# Second Brain AI - Project Constitution

## Project Identity

**Name**: Second Brain AI  
**Version**: 1.0.0  
**License**: GNU Affero General Public License v3.0 (AGPL-3.0)  
**Purpose**: Offline-first, CPU-powered knowledge management assistant

## Core Principles

### 1. Offline-First Architecture
- All core functionality must work without internet connectivity
- No cloud APIs for document processing or knowledge retrieval
- Local storage using SQLite for all data persistence
- Users have complete control over their data

### 2. CPU-Only Processing
- No GPU/CUDA dependencies
- All AI processing runs on CPU
- Optimized for accessibility and compatibility
- Works on standard hardware without specialized equipment

### 3. Privacy and Data Sovereignty
- All documents stored locally on user's device
- No automatic data synchronization to external servers
- Users own and control their knowledge base
- Transparent data handling practices

### 4. Open Source Commitment
- Licensed under AGPL-3.0 to ensure freedom
- All source code available for review and modification
- Community-driven development
- Contributions welcome and encouraged

### 5. Simplicity and Usability
- Clean, intuitive user interface
- Minimal configuration required
- Clear documentation and user guides
- Accessible to non-technical users

## Technical Standards

### Code Quality
- Type safety: TypeScript for frontend, type hints for Python
- Testing: Unit tests for all new features
- Documentation: Comprehensive inline and external docs
- Linting: Ruff, mypy, bandit for Python; ESLint for TypeScript

### Security
- Input validation on all API endpoints
- No hardcoded secrets or credentials
- Regular security audits with bandit and semgrep
- Secret scanning with gitleaks in CI/CD

### Performance
- Efficient document processing
- Optimized chunking algorithms
- Fast local search capabilities
- Responsive user interface

## Development Workflow

### Git Workflow
- Main branch: `main`
- Feature branches: `feature/description`
- Bug fix branches: `fix/description`
- Conventional commits required
- All changes via pull requests

### Code Review
- All changes require review
- At least one approval needed
- CI/CD must pass
- Documentation updates required

### Testing Requirements
- Unit tests for all new features
- Integration tests for API endpoints
- Frontend component tests
- Minimum 80% code coverage

## Feature Development Process

### 1. Specification
- Create feature spec in `.specify/specs/`
- Follow spec-driven development
- Include acceptance criteria
- Document technical approach

### 2. Implementation
- Follow existing code patterns
- Write tests alongside code
- Update documentation
- Follow coding standards

### 3. Review
- Code review by maintainers
- CI/CD checks must pass
- Security review for sensitive changes
- Documentation review

### 4. Deployment
- Semantic versioning
- Update CHANGELOG.md
- Tag releases
- Deploy to production

## Governance

### Decision Making
- Maintainers have final say
- Community input encouraged
- RFC process for major changes
- Transparency in decisions

### Conflict Resolution
- Respectful discourse required
- Maintainer mediation if needed
- Community standards enforced
- Code of Conduct applies

## Amendment Process

This constitution can be amended by:
1. Proposal submitted as issue
2. Discussion period of 7 days
3. Maintainer approval
4. Documentation update

---

**Ratified**: 2025  
**Last Amended**: 2025  
**Maintainers**: Second Brain AI Team