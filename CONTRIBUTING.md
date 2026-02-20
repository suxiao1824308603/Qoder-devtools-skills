# Contributing to Qoder DevTools Skills

Thank you for your interest in contributing!

## How to Contribute

### Reporting Issues

- Use GitHub Issues
- Include skill name and version
- Describe expected vs actual behavior
- Provide minimal reproduction steps

### Adding New Skills

1. Fork the repository
2. Create a new skill directory in `skills/`
3. Follow the structure:

```
skills/your-skill/
├── SKILL.md          # Required
├── reference.md      # Optional
└── scripts/          # Optional
```

4. Ensure SKILL.md has proper frontmatter:

```yaml
---
name: your-skill-name
description: Clear, third-person description of what this skill does and when to use it.
---
```

5. Submit a pull request

### Skill Quality Checklist

- [ ] SKILL.md under 500 lines
- [ ] Description includes WHAT and WHEN
- [ ] Uses consistent terminology
- [ ] Includes concrete examples
- [ ] No time-sensitive information
- [ ] File references are one level deep

### Improving Existing Skills

- Fix typos and improve clarity
- Add missing examples
- Update outdated patterns
- Improve validation scripts

## Code Style

### Markdown

- Use ATX-style headers (`#`)
- Code blocks with language hints
- Tables for structured data

### Python Scripts

- Follow PEP 8
- Add docstrings to public functions
- Include `if __name__ == "__main__"` guard

## Review Process

1. Maintainers review within 1 week
2. Address feedback in new commits
3. Squash merge on approval

## Questions?

Open a GitHub Discussion or Issue.
