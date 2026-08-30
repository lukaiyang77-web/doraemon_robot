# AGENTS.md

This file contains the highest-priority development rules for Codex and other AI agents working in Doraemon Robot.

## Working Rules

- Read the relevant modules, tests, and documentation before changing code.
- Prefer the smallest verifiable modification that solves the current task.
- Do not perform meaningless large-scale refactors.
- Do not rename or move major directories unless the task requires it or the user approves it.
- Preserve user changes. Never revert work you did not make unless explicitly asked.
- After modifying code, run the smallest relevant test or diagnostic command.
- Record important architecture decisions in `docs/decisions/`.

## Architecture Boundaries

- Doraemon Core must stay decoupled from Robot Body and Runtime.
- Brain, Memory, and Emotion must not be strongly coupled to concrete hardware.
- Core modules must not directly require ROS2, Isaac Sim, Isaac Lab, CUDA, or real robot hardware.
- Simulation and real robot control should use shared interfaces wherever practical.
- New modules must expose a clear interface and state which layer they belong to.
- Adapters may depend on external runtimes, but the core package must remain importable without those runtimes.
- Windows development must not fail core tests just because ROS2, Isaac, CUDA, or robot hardware are unavailable.

## Path And Platform Rules

- Core code must be cross-platform across Windows and Ubuntu.
- Do not hardcode machine-specific absolute paths such as `D:\...`, `C:\...`, or `/home/...` in core modules.
- Prefer `pathlib.Path` for file paths.
- Isolate Windows-only and Linux-only behavior behind adapters or infrastructure utilities.

## Dependency Rules

- Do not introduce heavyweight frameworks without a concrete current need.
- Do not add dependencies only because they may be useful in the future.
- Do not install or wire in LangChain, LangGraph, Neo4j, Redis, ROS2, Isaac Sim, model runtimes, or LLM APIs unless the user explicitly starts that phase.

## Safety Rules

- AI agents must not directly command a physical robot to perform dangerous actions.
- Future real robot control must pass through a Safety Layer.
- Do not bypass the Safety Layer.
- Hardware adapters must make safety boundaries explicit before any real actuation is enabled.

## Current Phase Constraints

Current phase is Phase 0: project infrastructure.

Do not implement formal LLM behavior, memory systems, emotion algorithms, personality algorithms, ROS2 integration, Isaac Sim integration, VLA, navigation, manipulation, or real robot hardware control during this phase.
