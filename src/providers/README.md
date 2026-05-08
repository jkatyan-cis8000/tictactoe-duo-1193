# providers/ - Cross-Cutting Concerns

This directory handles cross-cutting concerns: authentication, telemetry, logging, external connectors, feature flags.

## What belongs here

- Authentication and authorization
- Logging and telemetry
- External service connectors
- Feature flag providers
- Shared utilities for cross-cutting functionality

## What does NOT belong here

- Business logic
- Data storage
- UI rendering

## Imports allowed

- `types`
- `config`
- `utils`
- `providers` (circular within providers is OK for composite concerns)

## Purpose

Provide reusable infrastructure concerns that span multiple layers. This keeps cross-cutting
concerns centralized and configurable.
