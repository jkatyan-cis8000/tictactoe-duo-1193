# types/ - Pure Type Definitions

This directory contains pure type definitions only. No logic, no validation, no business rules.

## What belongs here

- Type definitions (interfaces, types, enums)
- Type aliases
- Shape definitions for all data structures

## What does NOT belong here

- Functions
- Classes with methods
- Validation logic
- Business rules

## Imports allowed

- `types` only (circular imports within types are OK)

## Purpose

Provide a single source of truth for all data shapes used across the application. This enables
type reuse and ensures consistent data structures throughout the codebase.
