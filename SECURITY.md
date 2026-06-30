# Security Policy

## 🔒 Security at Second Brain AI

Second Brain AI takes security seriously. This document outlines our security practices and how to report security vulnerabilities.

## Reporting Security Vulnerabilities

### How to Report

If you discover a security vulnerability, please report it responsibly:

1. **Email**: Send details to the maintainers (contact information in repository)
2. **GitLab Issue**: Create a private security issue if available
3. **Do NOT**: Open a public issue for security vulnerabilities

### What to Include

When reporting a vulnerability, please provide:

- **Description**: Clear description of the vulnerability
- **Impact**: Potential impact and severity
- **Reproduction**: Step-by-step instructions to reproduce
- **Affected Versions**: Which versions are affected
- **Suggested Fix**: If you have one

### Response Timeline

- **Acknowledgment**: Within 48 hours
- **Initial Assessment**: Within 1 week
- **Resolution**: Depends on severity
  - Critical: 1-7 days
  - High: 1-2 weeks
  - Medium: 2-4 weeks
  - Low: Next release

## Security Features

### Authentication

- **Passwordless**: Uses Telegram bot for authentication
- **QR Code Security**: 
  - 5-minute expiration
  - One-time use only
  - Cryptographically secure tokens
- **No Password Storage**: No passwords to steal or leak

### Data Protection

- **Local Storage**: All data stored locally on user's device
- **No Cloud Sync**: Documents never leave the user's device
- **SQLite Database**: Local database with no external access
- **File System**: Uploaded files stored locally

### Code Security

- **No Hardcoded Secrets**: Environment variables for all sensitive data
- **Input Validation**: Pydantic models validate all inputs
- **Error Handling**: Graceful error handling without information leakage
- **Type Safety**: TypeScript and Python type hints prevent bugs

### Dependencies

- **Regular Updates**: Dependencies kept up to date
- **Security Scanning**: Bandit for Python security issues
- **Minimal Dependencies**: Only necessary packages included
- **Pinned Versions**: requirements.txt uses specific versions

## Security Best Practices

### For Users

1. **Keep Software Updated**: Always use the latest version
2. **Secure Your Device**: Use device-level security (passwords, biometrics)
3. **Telegram Account**: Secure your Telegram account with 2FA
4. **Environment Files**: Never commit `.env` files
5. **Network Security**: Use secure networks when uploading documents

### For Developers

1. **Never Commit Secrets**: Use `.env` files and `.gitignore`
2. **Validate Input**: Always validate and sanitize user input
3. **Error Messages**: Don't expose sensitive information in errors
4. **Dependencies**: Regularly audit and update dependencies
5. **Code Review**: All changes reviewed for security implications

## Known Security Considerations

### Telegram Bot Authentication

- **Trust Model**: Users must trust the Telegram bot
- **Bot Token**: Must be kept secret and secure
- **Session Security**: QR sessions expire quickly (5 minutes)
- **User Verification**: Requires explicit user action

### Local Storage

- **Device Access**: Anyone with device access can access data
- **No Encryption**: Currently no encryption at rest (future enhancement)
- **Backup Security**: Users responsible for backup security

### Network

- **Local Network**: Backend runs on localhost by default
- **CORS**: Configured for development, should be restricted in production
- **HTTPS**: Should use HTTPS in production deployments

## Security Checklist for Deployment

### Before Production

- [ ] Change default SECRET_KEY in .env
- [ ] Restrict CORS origins (not `*`)
- [ ] Enable HTTPS/TLS
- [ ] Use strong database credentials
- [ ] Enable security headers
- [ ] Set up secret scanning (Gitleaks/TruffleHog)
- [ ] Configure firewall rules
- [ ] Enable audit logging
- [ ] Regular security updates
- [ ] Backup encryption
- [ ] Rate limiting on API endpoints

### Environment Variables

Never commit these to version control:
- `TELEGRAM_BOT_TOKEN`
- `SECRET_KEY`
- Database credentials
- API keys (if any added in future)

## Vulnerability Disclosure Policy

### We Ask That You:

- ✅ Report vulnerabilities privately
- ✅ Give us reasonable time to fix before public disclosure
- ✅ Provide detailed reproduction steps
- ✅ Avoid exploiting the vulnerability

### We Commit To:

- ✅ Acknowledge your report within 48 hours
- ✅ Provide regular updates on fix progress
- ✅ Credit you for the discovery (if desired)
- ✅ Not take legal action against ethical researchers

## Security Updates

Security updates will be released as patch versions (e.g., 1.0.1) and will be documented in CHANGELOG.md.

## Contact

For security concerns:
- **Repository**: https://code.swecha.org/Pooja_kumawat/second-brain-ai
- **Security Issues**: Use private security reporting if available

## Acknowledgments

We thank all security researchers and users who help keep Second Brain AI secure.

---

**Last Updated**: 2025
**Maintainers**: Second Brain AI Team