# Doraemon Robot

Doraemon Robot is a long-term robotics research project for building a persistent companion robot: not just a chatbot, smart speaker, or ordinary mechanical platform, but a gradually evolving Doraemon-like system with identity, memory, personality, emotion, motivation, perception, embodiment, and learning.

The project begins with a software-only companion brain and grows toward simulated and physical robot bodies over multiple years.

## Long-term Goal

The long-term goal is a robot that can keep a stable identity, remember long-running interactions, model people and places, express emotion through language and motion, act from internal drives, and learn safely from experience.

Key future capabilities include:

- Persistent identity and self state
- Working, episodic, semantic, relationship, and skill memory
- Slowly evolving personality
- Emotion state that affects language, voice, motion, and decisions
- Drives such as curiosity, social need, helpfulness, safety, battery need, and exploration
- Multimodal perception across vision, audio, people, environment, and touch
- Embodied actions including gaze, expressive motion, navigation, and manipulation
- World and relationship models
- Continual learning through an experience-to-deployment loop

## Roadmap

- **V0.0 - Virtual Doraemon:** software-only persistent self, memory boundaries, personality, emotion, drives, goal management, and proactive behavior.
- **V0.1 - Desktop Companion:** camera, microphone, speaker, head yaw/pitch, gaze, and expressive motion.
- **V0.2 - Mobile Companion:** wheeled base, SLAM, navigation, person following/search, and autonomous charging.
- **V0.3 - Manipulation:** dual arms, grippers, motion planning, manipulation, VLA, and human-robot handover.
- **V0.5 - Social Intelligence:** user model, relationship model, social intelligence, theory of mind, and long-term interaction.
- **V0.7 - Proactive Embodied Robot:** world model, goal manager, autonomous task planning, proactive behavior, and general household behavior.
- **V1.0 - Doraemon-like Robot:** persistent personality, rich emotion, tactile skin, safe compliant interaction, continual learning, and general embodied intelligence.

See [docs/roadmap.md](docs/roadmap.md) for the version plan.

## Architecture

Doraemon Robot separates the robot's long-lived mind from the runtime or body that hosts it.

Conceptual flow:

```text
Persistent Self
-> World State
-> Memory / Personality / Emotion
-> Drives
-> Goal Manager
-> Planner
-> Action
```

Action routes to:

```text
Speech
Expressive Motion
Navigation
Manipulation
```

The core package must not depend directly on ROS2, Isaac Sim, CUDA, or physical robot hardware. Those systems connect through interfaces and adapters.

See [docs/architecture.md](docs/architecture.md) and [docs/decisions/0001-core-body-separation.md](docs/decisions/0001-core-body-separation.md).

## Current Phase

Current phase: **Phase 0 - Project Infrastructure**.

This phase establishes repository structure, documentation, development rules, a lightweight Python package, and environment diagnostics. It intentionally does not implement LLM integration, memory algorithms, emotion algorithms, ROS2, Isaac Sim, navigation, VLA, or robot hardware control.

## Development Principles

- Keep Doraemon Core independent from simulation, ROS2, Isaac, and hardware runtimes.
- Prefer small, verifiable changes over broad speculative design.
- Keep core Python code cross-platform across Windows and Ubuntu.
- Use `pathlib.Path` instead of hardcoded absolute paths.
- Isolate Windows-only and Linux-only behavior.
- Do not add heavy frameworks or future-only dependencies without a concrete need.
- Run tests and diagnostics after changes.
- Record important architectural decisions in `docs/decisions/`.
- All future real robot control must pass through a safety layer.

## Development Workflow

Primary development starts on Windows:

```text
Windows Development
-> Git Commit
-> GitHub
-> Ubuntu git pull
-> Simulation / ROS2 / Robotics Validation
```

The core package should remain importable and testable on Windows even when ROS2, Isaac Sim, CUDA, or robot hardware are not installed.

## Quick Start

Check the local development environment:

```powershell
python scripts/doctor.py
```

Compile the Python sources:

```powershell
python -m compileall .
```

Run tests:

```powershell
python -m unittest discover -s tests
```
