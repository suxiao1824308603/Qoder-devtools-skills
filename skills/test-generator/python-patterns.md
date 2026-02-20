# Python Test Patterns

Advanced testing patterns for Python.

## Parametrized Tests

```python
@pytest.mark.parametrize("input,expected", [
    (1, 1),
    (2, 4),
    (3, 9),
    (-1, 1),
])
def test_square(input, expected):
    assert square(input) == expected
```

## Mocking

```python
from unittest.mock import Mock, patch

def test_api_call():
    with patch('module.requests.get') as mock_get:
        mock_get.return_value.json.return_value = {"data": "test"}
        result = fetch_data()
        assert result == {"data": "test"}
        mock_get.assert_called_once()
```

## Async Tests

```python
import pytest

@pytest.mark.asyncio
async def test_async_function():
    result = await async_fetch()
    assert result is not None
```

## Class Testing

```python
class TestUserService:
    @pytest.fixture
    def service(self):
        return UserService(db=Mock())
    
    def test_create_user(self, service):
        user = service.create("test@example.com")
        assert user.email == "test@example.com"
    
    def test_duplicate_email_raises(self, service):
        service.db.exists.return_value = True
        with pytest.raises(DuplicateError):
            service.create("exists@example.com")
```

## Coverage Commands

```bash
# Run with coverage
pytest --cov=src --cov-report=html

# Check minimum coverage
pytest --cov=src --cov-fail-under=80
```
