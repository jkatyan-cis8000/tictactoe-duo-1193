# ui/ - User-Facing Surfaces

This directory contains all user-facing interfaces: CLI, web, GUI, etc.

## What belongs here

- CLI command handlers
- Web endpoints and controllers
- UI components and views
- Input parsing at boundaries
- Request/response handling

## What does NOT belong here

- Business logic (use service/)
- Direct database access (use repo/)
- Core validation logic (parse at boundary, validate in service)

## Imports allowed

- `types`
- `config`
- `service`
- `runtime`
- `providers`
- `ui` (circular within ui is OK for composed views)

## Purpose

Handle all user interaction and present data to users. UI code should delegate business logic to
services and only handle presentation and user input.
