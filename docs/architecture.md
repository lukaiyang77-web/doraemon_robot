# Architecture

Doraemon Robot is organized around a stable separation between the long-lived companion mind and the body/runtime that expresses it.

The project can run as a virtual companion, a desktop companion, a simulator robot, a ROS2 robot, or a physical robot without changing the conceptual core.

## System Flow

The long-term cognitive flow is:

```text
Persistent Self
-> World State
-> Memory / Personality / Emotion
-> Drives
-> Goal Manager
-> Planner
-> Action
```

Action then routes through capability-specific channels:

```text
Action
-> Speech
-> Expressive Motion
-> Navigation
-> Manipulation
```

## Core Concepts

### Persistent Self

Persistent Self represents the robot's continuing identity. It should survive process restarts and runtime changes. It is not just a prompt; it is the anchor for identity, preferences, continuity, and long-running relationship state.

### World State

World State represents the robot's current understanding of people, objects, places, events, spatial state, and environment state. It should be updated from perception and action outcomes, then exposed to decision-making in a runtime-independent way.

### Memory, Personality, And Emotion

Memory, Personality, and Emotion are internal state systems.

- Memory will eventually include working, episodic, semantic, relationship, and skill memory.
- Personality should evolve slowly as durable internal state.
- Emotion should be dynamic and influence language, voice, motion, and decisions.

In Phase 0 these systems are architectural placeholders only.

### Drives

Drives produce internal pressure for action. Future examples include curiosity, social need, helpfulness, safety, battery need, and exploration.

### Goal Manager

The Goal Manager turns internal drives, user requests, world state, and safety constraints into prioritized goals.

### Planner

The Planner converts selected goals into possible actions. In later versions it may plan across speech, movement, navigation, and manipulation.

### Action

Actions are high-level intents emitted by the core. They should not directly call hardware APIs. Instead, actions pass through interfaces and adapters.

## Core, Interface, Adapter

### Core

Core contains the runtime-independent Doraemon mind:

- Persistent self
- World state
- Memory boundaries
- Personality boundaries
- Emotion boundaries
- Drives
- Goal management
- Planning
- High-level action selection

Core must not import ROS2, Isaac Sim, Isaac Lab, CUDA-specific libraries, or physical hardware SDKs.

### Interfaces

Interfaces define what the core can ask the outside world to do or report.

Examples:

- Speech output
- Perception input
- Expressive motion
- Navigation
- Manipulation
- Safety checks

Interfaces should be small, explicit, and testable without a robot.

### Adapters

Adapters connect interfaces to concrete runtimes:

- Virtual runtime
- Desktop devices
- ROS2 nodes
- Isaac Sim / Isaac Lab
- Physical hardware

Adapters may depend on platform-specific or heavyweight libraries. Those dependencies must not leak into the core package.

## Current Repository Shape

Phase 0 keeps the existing top-level project directories and introduces a lightweight Python package under `src/doraemon`.

Long-term code can move toward:

```text
src/doraemon/
  core/
  interfaces/
  perception/
  motion/
  adapters/
    llm/
    ros2/
    isaac/
    hardware/
```

Top-level directories such as `simulation/`, `robot_description/`, `ros2/`, `hardware/`, `infra/`, `agents/`, `tests/`, `scripts/`, and `docs/` remain project-level areas for runtime assets, infrastructure, validation, and documentation.

No full migration is needed in Phase 0.
