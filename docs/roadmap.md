# Roadmap

This roadmap describes capability phases. Later phases may overlap in research, but implementation should keep the core/body separation intact.

## V0.0 - Virtual Doraemon

**Goal:** Build the software-only version of Doraemon as a persistent virtual companion.

**Core capabilities:**

- Persistent self boundary
- Memory architecture boundary
- Personality architecture boundary
- Emotion architecture boundary
- Drive and goal-management concepts
- Proactive behavior model
- Runtime-independent interfaces

**Expected outputs:**

- Importable Python core package
- Core interfaces and test harnesses
- Local persistence experiments
- Virtual interaction loop
- Architecture and ADR documentation

**Not in this phase:**

- Physical robot control
- ROS2 dependency in core
- Isaac Sim dependency in core
- VLA
- Navigation
- Manipulation
- Production memory or emotion algorithms

## V0.1 - Desktop Companion

**Goal:** Add desktop embodiment through local input/output devices.

**Core capabilities:**

- Camera and microphone adapters
- Speaker output
- Head yaw/pitch interface
- Gaze and expressive motion interface
- Basic perception-to-action loop

**Expected outputs:**

- Desktop companion runtime
- Device adapters isolated from core
- Basic expressive behaviors
- Local safety rules for non-mobile motion

**Not in this phase:**

- Mobile base navigation
- Household manipulation
- Autonomous charging
- Real-time whole-body planning

## V0.2 - Mobile Companion

**Goal:** Give Doraemon mobile presence in a mapped environment.

**Core capabilities:**

- Wheeled base adapter
- SLAM integration boundary
- Navigation interface
- Person following
- Person search
- Autonomous charging concepts

**Expected outputs:**

- Mobile simulation or robot runtime
- Navigation and tracking tests
- Safety checks for movement
- Environment map integration

**Not in this phase:**

- Dual-arm manipulation
- Human-robot handover
- General household task execution

## V0.3 - Manipulation

**Goal:** Add arm and gripper capabilities behind safe manipulation interfaces.

**Core capabilities:**

- Dual-arm interface
- Gripper interface
- Motion planning adapter boundary
- Manipulation task representation
- VLA research boundary
- Human-robot handover safety model

**Expected outputs:**

- Manipulation simulation tasks
- Adapter-level motion planning integration
- Safety-gated grasp and handover behaviors

**Not in this phase:**

- Fully general household autonomy
- Unsupervised real-world manipulation
- Bypassing safety validation

## V0.5 - Social Intelligence

**Goal:** Improve long-term social interaction and relationship continuity.

**Core capabilities:**

- User model
- Relationship model
- Social context tracking
- Theory-of-mind inspired reasoning
- Long-term interaction evaluation

**Expected outputs:**

- Relationship-state storage
- Multi-user interaction tests
- Social behavior guidelines
- Evaluation scenarios

**Not in this phase:**

- Guaranteed emotional correctness
- Unbounded autonomous persuasion
- Unsafe dependency-forming behaviors

## V0.7 - Proactive Embodied Robot

**Goal:** Combine world modeling, goal management, planning, and embodied action into proactive household behavior.

**Core capabilities:**

- Richer world model
- Autonomous task planning
- Drive-to-goal loop
- Proactive behavior policies
- Household behavior evaluation

**Expected outputs:**

- Proactive task scenarios
- Planner and action-router tests
- Long-running runtime experiments
- Safety and interruption handling

**Not in this phase:**

- Removing human oversight from risky actions
- Open-ended physical autonomy without safety gates

## V1.0 - Doraemon-like Robot

**Goal:** Reach an integrated Doraemon-like companion robot with persistent identity, rich emotion, safe embodiment, and continual learning.

**Core capabilities:**

- Persistent personality
- Rich emotion
- Tactile sensing integration
- Safe compliant interaction
- Continual learning loop
- General embodied intelligence research stack

**Expected outputs:**

- Integrated companion robot system
- Simulation and real-world validation reports
- Safety layer and evaluation suite
- Experience-to-learning pipeline

**Not in this phase:**

- Unsafe autonomous behavior
- Hardware control outside safety boundaries
- Treating a single model prompt as the robot's whole identity
