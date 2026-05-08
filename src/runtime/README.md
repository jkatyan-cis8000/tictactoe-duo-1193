# runtime/ - App Lifecycle and Orchestration

This directory handles application lifecycle, startup, shutdown, and wiring together components.

## What belongs here

- Application entry points
- Lifecycle management (startup, shutdown, graceful degradation)
- Dependency injection / wiring
- Event handling and orchestration
- Server/client startup code

## What does NOT belong here

- Business logic (use service/)
- Data access (use repo/)
- UI rendering (use ui/)
- Pure utilities (use utils/)

## Imports allowed

- `types`
- `config`
- `repo`
- `service`
- `providers`
- `runtime` (circular within runtime is OK for orchestration)

## Purpose

Orchestrate the application lifecycle and coordinate between layers. This is where the "glue" code
lives that wires services together with their dependencies.
