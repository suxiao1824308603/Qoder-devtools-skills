# Qoder DevTools Skills

A collection of developer-focused Agent Skills for [Qoder](https://qoder.com). These skills automate common development workflows from commit messages to documentation generation.

## Skills Overview

| Skill | Description | Pattern |
|-------|-------------|---------|
| [commit-message](skills/commit-message/) | Generate conventional commit messages | Examples |
| [changelog-generator](skills/changelog-generator/) | Create Keep a Changelog format changelogs | Template |
| [code-review](skills/code-review/) | Systematic code review workflow | Workflow |
| [test-generator](skills/test-generator/) | Generate pytest unit tests | Progressive Disclosure |
| [refactor-assistant](skills/refactor-assistant/) | Guide code refactoring | Conditional Workflow |
| [doc-generator](skills/doc-generator/) | Generate Python documentation | Feedback Loop |

## Installation

### Project-level (share with team)

Copy the `skills/` directory to your project:

```bash
cp -r skills/ your-project/.qoder/skills/
```

### User-level (personal use)

Copy to your home directory:

```bash
# Linux/macOS
cp -r skills/* ~/.qoder/skills/

# Windows
xcopy /E skills\* %USERPROFILE%\.qoder\skills\
```

## Usage

Skills are automatically detected by Qoder. Simply describe what you want:

```
> Help me write a commit message for my changes
> Generate tests for the UserService class
> Review this code for security issues
```

Or invoke directly:

```
> /commit-message
> /test-generator
> /code-review
```

## Skill Design Patterns

This collection demonstrates 6 core skill design patterns:

### 1. Examples Pattern
Provide concrete input/output examples for the agent to follow.
See: [commit-message](skills/commit-message/SKILL.md)

### 2. Template Pattern
Define exact output structure with placeholders.
See: [changelog-generator](skills/changelog-generator/SKILL.md)

### 3. Workflow Pattern
Step-by-step process with checkpoints.
See: [code-review](skills/code-review/SKILL.md)

### 4. Progressive Disclosure
Essential info upfront, details in linked files.
See: [test-generator](skills/test-generator/SKILL.md)

### 5. Conditional Workflow
Branch based on situation analysis.
See: [refactor-assistant](skills/refactor-assistant/SKILL.md)

### 6. Feedback Loop
Iterate until validation passes.
See: [doc-generator](skills/doc-generator/SKILL.md)

## Creating Your Own Skills

Learn from this collection and create your own:

1. Study the patterns in this repo
2. Use Qoder's `/create-skill` command
3. Follow the [SKILL.md structure](docs/skill-design-guide.md)

Key principles:
- Keep SKILL.md under 500 lines
- Write specific, third-person descriptions
- Use progressive disclosure for details
- Include concrete examples

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE)
