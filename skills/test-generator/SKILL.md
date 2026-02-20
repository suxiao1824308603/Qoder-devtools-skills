---
name: test-generator
description: Generate unit tests and integration tests for Python code. Use when the user wants to create tests, improve test coverage, or add test cases for existing functions.
---

# Test Generator

Generate comprehensive tests for Python code using pytest.

## Quick Start

1. Analyze the function/class to test
2. Identify test cases (happy path, edge cases, errors)
3. Generate test code using patterns below
4. Run tests to verify

## Basic Test Template

```python
import pytest
from module import function_to_test

class TestFunctionName:
    """Tests for function_name."""
    
    def test_happy_path(self):
        """Test normal expected behavior."""
        result = function_to_test(valid_input)
        assert result == expected_output
    
    def test_edge_case(self):
        """Test boundary conditions."""
        result = function_to_test(edge_input)
        assert result == edge_expected
    
    def test_error_handling(self):
        """Test error conditions."""
        with pytest.raises(ExpectedError):
            function_to_test(invalid_input)
```

## Test Case Categories

| Category | What to Test |
|----------|--------------|
| Happy path | Normal inputs, expected behavior |
| Edge cases | Empty, null, min/max values |
| Error cases | Invalid inputs, exceptions |
| Boundary | Limits, off-by-one |

## Fixtures

```python
@pytest.fixture
def sample_data():
    """Provide test data."""
    return {"id": 1, "name": "test"}

def test_with_fixture(sample_data):
    result = process(sample_data)
    assert result.id == 1
```

## Additional Resources

- For Python-specific patterns: [python-patterns.md](python-patterns.md)
- Validation script: `python scripts/check_coverage.py`
