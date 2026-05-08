# utils/ - Pure Helpers

This directory contains pure helper functions with no domain logic and no internal imports.

## What belongs here

- Pure utility functions
- String manipulation helpers
- Number/formatting helpers
- General-purpose functions with no dependencies

## What does NOT belong here

- Business logic
- Domain-specific functions
- Imports from other internal modules (only external packages allowed)
- Stateful operations
- Side effects

## Imports allowed

- `utils` only (pure functions only, no internal imports)

## Purpose

Provide reusable pure functions that can be used anywhere without creating coupling between layers.
These functions should be completely generic and domain-agnostic.
