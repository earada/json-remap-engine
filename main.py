"""Example usage of the json-remap-engine package."""

import json

from json_remap_engine import (
    create_remove_rule,
    create_replace_rule,
    format_patch,
    run_transformer,
)


def main():
    """Demonstrate basic usage of the JSON remapping engine."""
    # Example document
    document = {
        "user": {
            "name": "John Doe",
            "email": "john@example.com",
            "age": 30,
            "password": "secret123",
        },
        "metadata": {"created": "2024-01-01", "updated": "2024-01-15"},
    }

    # Define transformation rules
    rules = [
        # Remove sensitive data
        create_remove_rule("$.user.password"),
        # Replace email with a sanitized version
        create_replace_rule("$.user.email", "****@example.com"),
    ]

    # Run the transformer
    result = run_transformer(document, rules)

    # Display results
    print("Transformation Result:")
    print(f"Success: {result['ok']}")
    print("\nTransformed Document:")
    print(json.dumps(result["document"], indent=2))
    print("\nApplied Operations:")
    print(format_patch(result["operations"]))

    if result["errors"]:
        print(f"\nErrors: {result['errors']}")
    if result["warnings"]:
        print(f"\nWarnings: {result['warnings']}")


if __name__ == "__main__":
    main()
