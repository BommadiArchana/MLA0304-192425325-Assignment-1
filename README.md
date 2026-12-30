# MLA0304-192425325-Assignment-1
# MLA03 – REINFORCEMENT LEARNING
## ASSIGNMENT 1 – CO1

### Design, Implement and Evaluate an Intelligent Reinforcement Learning Agent for Autonomous Warehouse Robot Navigation

## Student Information

| Details | Information |
|---|---|
| Student Name | B. Archana |
| Register Number | 192425325 |
| Course Code | MLA03 |
| Course Name | Reinforcement Learning |
| Course Outcome | CO1 |
| Assignment | Assignment 1 |
| Maximum Marks | 50 |
| Assignment Type | Individual Assignment |

---

## 1. Project Overview

This project focuses on designing, implementing and evaluating an intelligent Reinforcement Learning (RL) agent for autonomous warehouse robot navigation.

An autonomous mobile robot operates in a dynamic warehouse environment where it must navigate between storage locations, collect goods and deliver them to designated destinations.

The warehouse contains multiple pathways, shelves, obstacles, restricted zones, workers and other robots. The robot must make intelligent decisions to avoid obstacles, minimise travel time, reduce energy consumption and reach its destination safely.

Reinforcement Learning enables the robot to learn suitable navigation strategies through interaction with the environment and feedback in the form of rewards and penalties.

## 2. Project Objectives

The main objectives of this assignment are:

- Understand the fundamentals of Reinforcement Learning.
- Identify the agent, environment, state, action and reward.
- Formulate warehouse navigation as a Markov Decision Process.
- Design deterministic and stochastic navigation policies.
- Understand state-value and action-value functions.
- Apply Bellman equations for value estimation.
- Analyse exploration and exploitation.
- Implement Multi-Armed Bandit algorithms.
- Implement and analyse the Upper Confidence Bound algorithm.
- Explore Python, NumPy, Matplotlib, TensorFlow and Keras.
- Design a dynamic obstacle avoidance model.
- Develop an integrated RL-based robot navigation system.
- Compare navigation algorithms and recommend a suitable strategy.

## 3. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming and implementation |
| NumPy | Numerical calculations and array operations |
| Matplotlib | Graphs and performance visualization |
| TensorFlow | Neural-network development |
| Keras | Neural-network construction and training |
| GitHub | Version control and project submission |
| VS Code / Python IDLE | Writing and executing Python programs |

## 4. Software Requirements

- Python 3.10 or later
- NumPy
- Matplotlib
- TensorFlow
- Keras (included with TensorFlow)
- Git and GitHub account
- Visual Studio Code or another Python editor

## 5. Installation and Setup

### Step 1: Check Python Installation

```bash
python --version
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Required Libraries

```bash
python -m pip install numpy matplotlib tensorflow
```

### Step 5: Verify Installation

```bash
python -c "import numpy, matplotlib, tensorflow; print('Libraries installed successfully')"
```

## 6. Assignment Tasks

### Task 01 – Analyse the Reinforcement Learning Framework

Identifies the five major elements of Reinforcement Learning: agent, environment, state, action and reward. Explains robot-environment interaction and develops a suitable reward function for safe navigation.

### Task 02 – Formulate the Markov Decision Process

Defines the MDP tuple (S, A, P, R, γ), constructs a sample state space and explains transition probabilities, the Markov property and discount factor.

### Task 03 – Design Deterministic and Stochastic Policies

Explains deterministic and stochastic policies and demonstrates how an autonomous robot selects navigation actions under different policies.

### Task 04 – Analyse State-Value and Action-Value Functions

Explains state-value and action-value functions and their importance in estimating future rewards and selecting suitable robot navigation actions.

### Task 05 – Apply Bellman Equations

Explains Bellman expectation and optimality equations and demonstrates their application in calculating expected future rewards.

### Task 06 – Explore Exploration and Exploitation

Analyses the balance between exploration and exploitation and explains the importance of selecting new actions and using previously learned information.

### Task 07 – Implement Multi-Armed Bandit Algorithms

Explores the Multi-Armed Bandit problem and applies the epsilon-greedy algorithm to compare alternative warehouse navigation strategies.

### Task 08 – Implement and Compare the Upper Confidence Bound Algorithm

Explains the UCB algorithm, implements action selection and compares its exploration, exploitation and reward performance with epsilon-greedy.

### Task 09 – Explore Python, TensorFlow and Keras Libraries for RL

Explores Python libraries used in RL applications and demonstrates robot-state representation and a basic neural network for navigation-state value estimation.

**Python file:** `task9_rl_libraries.py`

### Task 10 – Design a Dynamic Obstacle Avoidance Model

Develops a warehouse grid environment and demonstrates how a robot detects a dynamic obstacle and identifies an alternative safe path.

**Python file:** `task10_obstacle_avoidance.py`

### Task 11 – Develop an Integrated RL-Based Robot Navigation System

Combines the RL framework, MDP, policies, value functions and Bandit algorithms to propose an integrated warehouse robot navigation system.

**Python file:** `task11_integrated.py`

### Task 12 – Evaluate and Recommend an Optimal RL Navigation Strategy

Compares different navigation algorithms and recommends an appropriate approach based on reward, exploration, exploitation and navigation safety.

**Python file:** `task12_comparison.py`

## 7. Repository Structure

```text
MLA03-192425325-Assignment1/
│
├── README.md
│
├── Task01/
│   ├── answer.md
│   └── evidence/
│
├── Task02/
│   ├── answer.md
│   └── evidence/
│
├── Task03/
│   ├── answer.md
│   └── evidence/
│
├── Task04/
│   ├── answer.md
│   └── evidence/
│
├── Task05/
│   ├── answer.md
│   └── evidence/
│
├── Task06/
│   ├── answer.md
│   └── evidence/
│
├── Task07/
│   ├── answer.md
│   ├── task7_bandit.py
│   └── evidence/
│
├── Task08/
│   ├── answer.md
│   ├── task8_ucb.py
│   └── evidence/
│
├── Task09/
│   ├── answer.md
│   ├── task9_rl_libraries.py
│   └── evidence/
│
├── Task10/
│   ├── answer.md
│   ├── task10_obstacle_avoidance.py
│   └── evidence/
│
├── Task11/
│   ├── answer.md
│   ├── task11_integrated.py
│   └── evidence/
│
└── Task12/
    ├── answer.md
    ├── task12_comparison.py
    └── evidence/
```

## 8. How to Execute the Python Programs

Open the terminal in the main project directory.

Run the practical programs individually:

```bash
python Task07/task7_bandit.py
python Task08/task8_ucb.py
python Task09/task9_rl_libraries.py
python Task10/task10_obstacle_avoidance.py
python Task11/task11_integrated.py
python Task12/task12_comparison.py
```

**Note:** Use the exact Python filenames saved in your folders. The Task 7 and Task 8 filenames above are suggested names; change them if your actual files use different names.

## 9. Evidence and Screenshots

The `evidence` folder inside each task contains supporting diagrams, screenshots and other relevant materials.

Evidence includes:

- Reinforcement Learning framework diagrams.
- MDP and transition-probability tables.
- Deterministic and stochastic policy diagrams.
- State-value and action-value illustrations.
- Bellman equation calculations.
- Exploration and exploitation illustrations.
- Multi-Armed Bandit comparison diagrams.
- UCB algorithm output and comparison graphs.
- Python program execution screenshots.
- Neural-network architecture and training graphs.
- Warehouse grid and dynamic obstacle avoidance diagrams.
- Integrated RL navigation architecture.
- Navigation strategy comparison graphs.

Screenshots of actual Python execution are included to demonstrate the implementation and results.

## 10. Expected Learning Outcomes

After completing this assignment, the following learning outcomes are achieved:

1. Understand the fundamental concepts of Reinforcement Learning.
2. Analyse the interaction between an intelligent agent and its environment.
3. Formulate navigation problems using Markov Decision Processes.
4. Understand deterministic and stochastic policies.
5. Apply state-value and action-value functions.
6. Understand Bellman equations and reward calculations.
7. Analyse exploration and exploitation strategies.
8. Implement and compare Bandit algorithms.
9. Use Python libraries for Reinforcement Learning applications.
10. Design dynamic obstacle avoidance models.
11. Integrate different RL concepts into a navigation system.
12. Evaluate navigation algorithms and recommend suitable solutions.

## 11. Conclusion

This assignment provides practical and theoretical knowledge of Reinforcement Learning through an autonomous warehouse robot navigation scenario.

The twelve tasks cover RL fundamentals, Markov Decision Processes, policies, value functions, Bellman equations, exploration and exploitation, Bandit algorithms, neural-network libraries, obstacle avoidance and integrated navigation systems.

Python and its supporting libraries are used to demonstrate selected algorithms and analyse their performance.

The completed project provides an understanding of how Reinforcement Learning can support intelligent decision-making, safe navigation and efficient autonomous warehouse operations.

## 12. Author

**Student Name:** B. Archana

**Register Number:** 192425325

**Course:** MLA03 – Reinforcement Learning

**Assignment:** Assignment 1 – CO1



