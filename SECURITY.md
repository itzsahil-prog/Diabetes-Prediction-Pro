# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 2.0.x   | :white_check_mark: |
| 1.0.x   | :x:                |

## Reporting a Vulnerability

If you discover a security vulnerability, please report it by:

1. **DO NOT** open a public issue
2. Email the maintainer with details
3. Include steps to reproduce if possible
4. Allow reasonable time for a fix before public disclosure

## Security Considerations

### Data Privacy
- This application does not store patient data
- All predictions are computed in real-time
- No data is transmitted to external servers

### Model Security
- Model files are signed and verified
- Use only official releases from this repository
- Verify file integrity before deployment

### Medical Disclaimer
- This is NOT a medical device
- Not intended for clinical diagnosis
- For educational and research purposes only
- Always consult healthcare professionals

## Best Practices

### For Users
- Keep dependencies updated
- Use virtual environments
- Review code before deployment
- Follow HIPAA/data protection regulations if applicable

### For Contributors
- Never commit sensitive data
- Use environment variables for secrets
- Review security implications of changes
- Follow secure coding practices
