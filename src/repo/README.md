# repo/ - Data Access

This directory contains data access layers - interfaces and implementations for DB, files, external state.

## What belongs here

- Data access interfaces (repositories, adapters)
- Implementation of data access (DB queries, file I/O, API calls)
- Connection management
- Data mapping between storage and domain types

## What does NOT belong here

- Business logic
- Request validation
- UI concerns
- Pure computation

## Imports allowed

- `types`
- `config`
- `repo` (circular within repo is OK for layered access)

## Purpose

Isolate data access concerns from business logic. This enables:
- Easy testing with mocks
- Swapping data sources without affecting business logic
- Centralized data access patterns
