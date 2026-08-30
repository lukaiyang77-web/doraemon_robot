# ADR 0001: Separate Doraemon Core From Robot Body

## Status

Accepted

## Date

2026-08-30

## Context

Doraemon Robot is intended to evolve from a virtual companion into desktop, mobile, simulated, and physical robot forms. These runtimes will have very different dependencies and failure modes:

- Windows development machines may not have ROS2, Isaac Sim, Isaac Lab, CUDA, or robot hardware.
- Ubuntu robot and simulation machines may require ROS2, Isaac, GPU drivers, and hardware SDKs.
- Long-term identity, memory, personality, emotion, drives, and goals should survive changes in robot body.
- Safety requirements become stricter when actions affect physical devices.

If the core brain directly imports simulation, ROS2, or hardware libraries, then ordinary development and testing will become fragile. It would also make it harder to run Doraemon as a pure virtual companion.

## Decision

Doraemon Core must remain independent from Simulation, ROS2, Isaac, and Physical Robot implementations.

The core emits high-level intents through interfaces. Runtime-specific adapters translate those intents into speech, expressive motion, navigation, manipulation, or other concrete actions.

Core modules may define interfaces and data contracts, but they must not require heavyweight runtime dependencies.

## Consequences

Positive consequences:

- Core tests can run on Windows without ROS2 or Isaac installed.
- The same companion identity can later be hosted by different bodies.
- Simulation and hardware integrations can evolve independently.
- Safety boundaries can be placed between core decisions and real actuation.
- Optional runtime dependencies remain optional.

Tradeoffs:

- Interfaces must be designed carefully and maintained over time.
- Adapters may need extra translation code.
- Some runtime-specific capabilities cannot be exposed until the interface is explicit.

## Current Phase Guidance

During Phase 0, this decision is enforced through documentation, package boundaries, diagnostics, and tests. No ROS2, Isaac, CUDA, VLA, navigation, manipulation, LLM API, memory algorithm, or emotion algorithm is implemented in this phase.
