# Coding Standards Reference

Detailed standards for code review.

## Naming Conventions

| Element | Style | Example |
|---------|-------|---------|
| Variables | camelCase | `userName`, `itemCount` |
| Constants | UPPER_SNAKE | `MAX_RETRIES`, `API_URL` |
| Functions | camelCase | `getUserById()`, `validateInput()` |
| Classes | PascalCase | `UserService`, `HttpClient` |
| Files | kebab-case | `user-service.py`, `api-client.ts` |

## Function Guidelines

- Max 30 lines per function
- Single responsibility
- Max 4 parameters
- Return early for guard clauses

## Error Handling

```python
# Good: Specific exception
try:
    result = api.fetch(id)
except ApiNotFoundError:
    return None
except ApiTimeoutError:
    raise RetryableError()

# Bad: Catch-all
try:
    result = api.fetch(id)
except:
    pass
```

## Security Checklist

- [ ] User input validated
- [ ] SQL queries parameterized
- [ ] Output properly escaped
- [ ] Authentication verified
- [ ] Authorization checked
- [ ] Sensitive data encrypted
- [ ] No secrets in code
