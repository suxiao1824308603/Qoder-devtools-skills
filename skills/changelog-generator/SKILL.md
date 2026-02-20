---
name: changelog-generator
description: Generate and maintain CHANGELOG.md files following Keep a Changelog format. Use when the user wants to create a changelog, update release notes, or document version changes.
---

# Changelog Generator

Generate changelogs following [Keep a Changelog](https://keepachangelog.com/) format.

## Output Template

Use this exact structure:

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- New features

### Changed
- Changes in existing functionality

### Deprecated
- Soon-to-be removed features

### Removed
- Removed features

### Fixed
- Bug fixes

### Security
- Vulnerability fixes

## [1.0.0] - YYYY-MM-DD

### Added
- Initial release features

[Unreleased]: https://github.com/user/repo/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/user/repo/releases/tag/v1.0.0
```

## Workflow

1. Run `git log --oneline <last-tag>..HEAD` to get commits since last release
2. Categorize commits into Added/Changed/Fixed/etc.
3. Write user-facing descriptions (not commit messages)
4. Add version header with date
5. Update comparison links at bottom

## Section Guidelines

| Section | Content |
|---------|---------|
| Added | New features for the user |
| Changed | Changes in existing functionality |
| Deprecated | Features to be removed in future |
| Removed | Features removed in this release |
| Fixed | Bug fixes |
| Security | Security vulnerability patches |

## Rules

- Write for end users, not developers
- Use present tense ("Add" not "Added")
- Group related changes together
- Most recent version at top
- Keep `[Unreleased]` section for ongoing work
- Remove empty sections before release
