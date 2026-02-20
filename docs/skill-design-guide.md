# Skill Design Guide

A comprehensive guide to designing effective Qoder Agent Skills.

## Core Principles

### 1. Concise is Key

The agent is already smart. Only add information it doesn't already know.

**Good:**
```markdown
## Format
Use Google-style docstrings with Args, Returns, Raises sections.
```

**Bad:**
```markdown
## Format
Documentation is important for code maintainability. When writing documentation,
you should consider your audience and use clear language. Google-style docstrings
are a popular format that includes sections for arguments, return values...
(continues for 10 more lines)
```

### 2. Specific Descriptions

The description determines when a skill is triggered.

**Good:**
```yaml
description: Generate pytest unit tests for Python functions. Use when the user asks to create tests, improve coverage, or add test cases.
```

**Bad:**
```yaml
description: Helps with testing.
```

### 3. Progressive Disclosure

Put essentials in SKILL.md, details in separate files.

```
skill/
├── SKILL.md           # Quick start, main workflow
├── advanced.md        # Complex scenarios
└── reference.md       # API details
```

## Design Patterns

### Examples Pattern
Best for: Output format consistency

```markdown
**Example 1:**
Input: Added login button
Output: feat(auth): add login button component
```

### Template Pattern
Best for: Structured output

```markdown
## Output Template
```markdown
# [Title]
## Summary
[content]
## Details
[content]
```
```

### Workflow Pattern
Best for: Multi-step processes

```markdown
## Checklist
- [ ] Step 1: Analyze
- [ ] Step 2: Implement
- [ ] Step 3: Verify
```

### Conditional Workflow
Best for: Situation-dependent actions

```markdown
## Determine approach
**Small change?** -> Quick fix workflow
**Large refactor?** -> Incremental workflow
```

### Feedback Loop
Best for: Quality-critical tasks

```markdown
1. Generate output
2. Run validation: `python validate.py`
3. If errors, fix and go to step 2
4. Continue when validation passes
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Too verbose | Remove obvious explanations |
| Vague description | Add specific trigger terms |
| Deep file nesting | Keep references one level deep |
| Windows paths | Use forward slashes |
| Time-sensitive info | Remove or use collapsible sections |
