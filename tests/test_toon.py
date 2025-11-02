"""Tests for TOON encoding support."""

import pytest

from json_remap_engine import (
    TOON_AVAILABLE,
    OutputEncoding,
    create_replace_rule,
    encode_to_toon,
    run_transformer,
)


@pytest.mark.skipif(not TOON_AVAILABLE, reason="TOON library not installed")
def test_encode_simple_object():
    """Test encoding simple objects with defaults."""
    value = {"title": "Hello", "tags": ["a", "b", "c"], "count": 3}
    toon = encode_to_toon(value)

    # Basic shape assertions
    assert isinstance(toon, str)
    assert len(toon) > 0
    assert "title" in toon or "Hello" in toon


@pytest.mark.skipif(not TOON_AVAILABLE, reason="TOON library not installed")
def test_transformer_with_toon_encoding():
    """Test transformer with TOON output."""
    source = {"status": "draft", "items": [1, 2]}
    rules = [create_replace_rule("$.status", "published", id="publish")]

    result = run_transformer(
        source, rules, {"encoding": OutputEncoding.TOON}
    )

    assert result["document"] == {"status": "published", "items": [1, 2]}
    assert "output" in result
    assert isinstance(result["output"], str)
    assert result["contentType"] == "text/plain"
    assert result["encoding"] == OutputEncoding.TOON.value


def test_transformer_json_pretty():
    """Test JSON pretty encoding (default)."""
    obj = {"a": 1, "arr": [1, 2]}
    rules = []

    result = run_transformer(obj, rules, {"encoding": OutputEncoding.JSON_PRETTY})

    assert "\n" in result["output"]
    assert result["contentType"] == "application/json"
    assert result["encoding"] == OutputEncoding.JSON_PRETTY.value


def test_transformer_json_compact():
    """Test JSON compact encoding."""
    obj = {"a": 1, "arr": [1, 2]}
    rules = []

    result = run_transformer(obj, rules, {"encoding": OutputEncoding.JSON_COMPACT})

    assert result["output"] == '{"a":1,"arr":[1,2]}'
    assert "\n" not in result["output"]
    assert result["contentType"] == "application/json"


def test_toon_not_available_error():
    """Test that helpful error is raised when TOON is not available."""
    if TOON_AVAILABLE:
        pytest.skip("TOON is available, can't test unavailable case")

    with pytest.raises(ImportError) as exc_info:
        encode_to_toon({"test": "value"})

    assert "toon-llm" in str(exc_info.value).lower()
    assert "pip install toon-llm" in str(exc_info.value).lower()


def test_transformer_without_options():
    """Test that transformer still works without encoding options."""
    obj = {"a": 1}
    rules = []

    result = run_transformer(obj, rules)

    # Should not have encoding fields
    assert "output" not in result
    assert "encoding" not in result
    assert "contentType" not in result

    # Should have normal fields
    assert result["ok"] is True
    assert result["document"] == obj


if __name__ == "__main__":
    # Run all tests
    pytest.main([__file__, "-v"])
