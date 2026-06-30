# Spec-Kit: Spec-Driven Development

This directory contains the Spec-Kit configuration for Second Brain AI, enabling spec-driven development.

## Structure

```
.specify/
├── README.md                 # This file
├── constitution.md           # Project principles and governance
├── templates/                # Reusable templates
│   └── feature-spec-template.md
└── specs/                    # Feature specifications
    └── 001-qr-code-authentication.md
```

## Purpose

Spec-Kit provides a structured approach to feature development:

1. **Constitution**: Project-wide principles and standards
2. **Specifications**: Detailed feature requirements
3. **Templates**: Reusable formats for consistency

## Usage

### Creating a New Feature Spec

1. Copy template from `templates/feature-spec-template.md`
2. Create new file in `specs/` with sequential number (e.g., `002-feature-name.md`)
3. Fill in all sections of the template
4. Submit for review

### Spec Numbering

- Use sequential numbers: `001-`, `002-`, `003-`, etc.
- Use kebab-case for feature names
- Example: `002-offline-search.md`

### Required Sections

Every spec must include:
- Overview
- Problem Statement
- User Stories with Acceptance Criteria
- Technical Design
- Security Considerations
- Implementation Plan
- Success Metrics

## Governance

All feature development follows the constitution defined in `constitution.md`. Specifications must align with project principles and receive approval before implementation.

## Current Specifications

- **001-qr-code-authentication.md**: QR code authentication with Telegram bot (Implemented)

---

For more information, see the [Spec-Kit documentation](https://github.com/github/spec-kit).