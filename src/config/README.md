# config/ - Constants and Settings

This directory contains application constants, configuration values, and environment settings.

## What belongs here

- Application constants (limits, defaults, thresholds)
- Environment configuration
- Feature flags (static configuration, not runtime flags)
- Configuration schemas

## What does NOT belong here

- Business logic
- Runtime state
- Dynamic configuration loading (unless it's just reading env vars)
- Validation logic

## Imports allowed

- `types`
- `config`

## Purpose

Centralize all configuration values so they can be easily managed and referenced throughout the
application. Configuration here should be static or loaded at startup, not changed during runtime.
