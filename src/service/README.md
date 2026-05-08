# service/ - Business Logic

This directory contains the core business logic of the application.

## What belongs here

- Business rules and algorithms
- Domain logic
- Use cases and workflows
- Service interfaces and implementations

## What does NOT belong here

- UI concerns
- Direct database access (use repo/)
- Input validation (validate before calling services)
- Configuration values (use config/)

## Imports allowed

- `types`
- `config`
- `repo`
- `providers`
- `service` (circular within service is OK for composition)

## Purpose

Encapsulate the core business rules and workflows. Services should be testable without UI or
database dependencies, using mocks for repo access.
