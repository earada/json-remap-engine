"""TOON encoding support for json-remap-engine.

TOON is a compact, human-readable text format for JSON data optimized for LLMs.
This module wraps the toon-llm library and provides encoding utilities with
graceful degradation if the library is not installed.

See: https://github.com/davidpirogov/toon-llm
"""

from typing import Any, TypedDict

# Try to import TOON library
try:
    from toon import encode as toon_encode  # type: ignore

    TOON_AVAILABLE = True
except ImportError:
    TOON_AVAILABLE = False
    toon_encode = None  # type: ignore


class EncodeOptions(TypedDict, total=False):
    """TOON encoding options for API compatibility.

    Note: The toon-llm library uses its own internal defaults and doesn't
    expose configuration for these options through the encode() function.
    These options are accepted for compatibility with the JavaScript API
    but may not affect the actual encoding.

    Attributes:
        delimiter: Character(s) to use between columns (not configurable in toon-llm)
        indent: Number of spaces for indentation (not configurable in toon-llm)
        lengthMarker: Character to mark array/object lengths (not configurable in toon-llm)
    """

    delimiter: str
    indent: int
    lengthMarker: str


# Library defaults for TOON text output (for API compatibility)
# Note: toon-llm uses its own internal defaults
DEFAULT_TOON_OPTIONS: EncodeOptions = {
    "delimiter": "\t",
    "indent": 2,
    "lengthMarker": "#",
}


def encode_to_toon(value: Any, options: EncodeOptions | None = None) -> str:
    """
    Encode any JSON-compatible value into TOON format.

    Uses the toon-llm library for encoding. Options are accepted for API
    compatibility but toon-llm uses its own internal configuration.

    Args:
        value: The value to encode (dict, list, or primitive types)
        options: TOON encoding options (accepted but not used by toon-llm)

    Returns:
        TOON-formatted string

    Raises:
        ImportError: If toon-llm package is not installed

    Example:
        >>> data = {"name": "Alice", "tags": ["a", "b"]}
        >>> encode_to_toon(data)
        name Alice
        tags[2]
            a
            b
    """
    if not TOON_AVAILABLE or toon_encode is None:
        raise ImportError(
            "TOON encoding requires the 'toon-llm' package. "
            "Install it with: pip install toon-llm"
        )

    # Note: toon-llm's encode() function doesn't accept configuration options
    # We accept 'options' for API compatibility but don't pass them to the library
    return toon_encode(value)


__all__ = [
    "encode_to_toon",
    "DEFAULT_TOON_OPTIONS",
    "EncodeOptions",
    "TOON_AVAILABLE",
]
