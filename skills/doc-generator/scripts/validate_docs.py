#!/usr/bin/env python3
"""Validate Python docstrings in a directory."""

import ast
import sys
from pathlib import Path

def check_function(node: ast.FunctionDef) -> list[str]:
    """Check if a function has proper documentation."""
    errors = []
    
    if not ast.get_docstring(node):
        errors.append(f"Missing docstring: {node.name}")
        return errors
    
    docstring = ast.get_docstring(node)
    
    # Check for Args section if function has parameters
    params = [arg.arg for arg in node.args.args if arg.arg != 'self']
    if params and 'Args:' not in docstring:
        errors.append(f"{node.name}: Missing Args section")
    
    # Check for Returns section if function returns something
    for child in ast.walk(node):
        if isinstance(child, ast.Return) and child.value:
            if 'Returns:' not in docstring:
                errors.append(f"{node.name}: Missing Returns section")
            break
    
    return errors

def validate_file(filepath: Path) -> list[str]:
    """Validate all functions in a Python file."""
    errors = []
    
    try:
        tree = ast.parse(filepath.read_text())
    except SyntaxError as e:
        return [f"Syntax error in {filepath}: {e}"]
    
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if not node.name.startswith('_'):
                errors.extend(check_function(node))
    
    return errors

def main():
    """Validate documentation in the specified directory."""
    if len(sys.argv) < 2:
        print("Usage: validate_docs.py <directory>")
        sys.exit(1)
    
    directory = Path(sys.argv[1])
    all_errors = []
    
    for pyfile in directory.rglob("*.py"):
        errors = validate_file(pyfile)
        if errors:
            all_errors.extend([f"{pyfile}: {e}" for e in errors])
    
    if all_errors:
        print("Documentation errors found:")
        for error in all_errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("OK - All documentation valid")

if __name__ == "__main__":
    main()
