# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2025-01-02

### Added
- **Rename rule support** for in-place object key renaming
  - `create_rename_rule()` helper function
  - `RenameRule` type with literal and JSONPath target modes
  - Collision detection and validation for rename operations
  - Diagnostics show "rename" while JSON Patch uses "move" for RFC compliance
- **Optional encoded output** via `run_transformer(input, rules, options)`
  - `OutputEncoding` enum: `JSON_PRETTY`, `JSON_COMPACT`, `TOON`
  - `OUTPUT_ENCODING_DESCRIPTION` dict for UI labels
  - TOON support via `encode_to_toon()` and `DEFAULT_TOON_OPTIONS`
  - Integration with `toon-llm` library for TOON text format
  - Graceful degradation when TOON library not available
- New types: `EncodedOutput`, `RunTransformerOptions`, `EncodeOptions`

### Changed
- `Op` type now includes "rename" literal
- `run_transformer()` signature extended with optional encoding parameter
- Function overloads for type-safe return values based on options

## [0.2.0] - 2025-01-01

### Added
- Initial Python release with feature parity to JavaScript v0.2.0
- Core transformer with remove, replace, and move operations
- Rule creation helpers: `create_remove_rule()`, `create_replace_rule()`, `create_move_rule()`
- JSONPath compatibility layer for JavaScript-style syntax
- Comprehensive path utilities
- Full type hints with `py.typed` marker
- Test suite with 100% feature parity

## [0.1.0] - 2024-12-30

### Added
- Basic transformer implementation
- Core rule types and operations
- JSON Patch compliance (RFC 6902)
- Security hardening against prototype pollution
