"""Tests for example atom."""

import pytest
from atoms.example_atom.main import run


def test_run_basic():
    """Test basic functionality."""
    result = run("hello")

    assert result['success'] is True
    assert result['value'] == "HELLO"
    assert result['length'] == 5


def test_run_empty_string():
    """Test with empty string."""
    result = run("")

    assert result['success'] is True
    assert result['value'] == ""
    assert result['length'] == 0


def test_run_with_numbers():
    """Test with string containing numbers."""
    result = run("test123")

    assert result['success'] is True
    assert result['value'] == "TEST123"
    assert result['length'] == 7


@pytest.mark.parametrize("input_val,expected", [
    ("hello", "HELLO"),
    ("world", "WORLD"),
    ("PyThOn", "PYTHON"),
    ("123", "123"),
])
def test_run_parametrized(input_val, expected):
    """Test with multiple inputs."""
    result = run(input_val)
    assert result['value'] == expected
