# TASK 10 – DESIGN AND IMPLEMENT A DYNAMIC OBSTACLE AVOIDANCE MODEL

## 1. Introduction

An autonomous warehouse robot must navigate through different aisles to collect and deliver products. During navigation, it may encounter fixed obstacles such as shelves and walls, as well as dynamic obstacles such as moving workers, forklifts and other robots.

Dynamic obstacle avoidance is the process of detecting obstacles that change their position and selecting a safe alternative route.

In Reinforcement Learning, the robot observes its surroundings, selects an action and receives a reward or penalty. This helps the robot learn safe and efficient navigation behaviour.

The objective of this task is to design a warehouse grid environment and implement a basic Python simulation for obstacle avoidance.

## 2. Design of Warehouse Grid Environment

A grid-world environment is used to represent the warehouse. The warehouse is divided into rows and columns, and each cell represents a possible robot position.

The environment contains:

- Starting position of the robot.
- Destination or delivery location.
- Static obstacles such as shelves and walls.
- Dynamic obstacles such as moving robots and workers.
- Free cells through which the robot can travel.

### Example Warehouse Grid

The following symbols are used:

| Symbol | Meaning |
|---|---|
| R | Robot starting position |
| G | Destination |
| X | Static obstacle |
| D | Dynamic obstacle |
| . | Free navigation cell |

Example grid:

| . | R | . | . | . | . | . |
|---|---|---|---|---|---|---|
| . | X | . | X | . | X | . |
| . | . | . | X | . | . | . |
| X | X | . | . | . | X | . |
| . | . | . | X | . | . | . |
| . | X | . | . | . | X | . |
| . | . | . | . | . | . | G |

The robot must move from its starting position to the destination without entering blocked cells.

## 3. Definition of State Space

The state space represents the possible conditions of the robot and its surrounding environment.

The robot's state includes:

1. Current row position.
2. Current column position.
3. Destination position.
4. Location of nearby static obstacles.
5. Location of nearby dynamic obstacles.
6. Availability of surrounding navigation cells.

The robot's position can be represented as:

**S = (row, column, obstacle information, destination)**

For example:

**S = (0, 0, 0, 6, 6)**

This represents a robot at row 0 and column 0, with the destination at row 6 and column 6. The obstacle information is represented separately in the environment.

## 4. Possible Movement Actions

The robot has five possible movement actions.

| Action | Description |
|---|---|
| UP | Move one cell upwards. |
| DOWN | Move one cell downwards. |
| LEFT | Move one cell to the left. |
| RIGHT | Move one cell to the right. |
| WAIT | Remain in the current position temporarily. |

The robot selects an action after observing its current state and checking the surrounding cells.

An action that moves the robot outside the grid or into an occupied cell is not permitted.

## 5. Reward Function for Obstacle Avoidance

A reward function provides feedback to the robot after it performs an action.

The reward function encourages safe navigation and successful delivery while penalising collisions and unnecessary movement.

### Proposed Reward Function

| Event | Reward |
|---|---:|
| Reaching the destination | +100 |
| Moving closer to the destination | +5 |
| Normal movement | -1 |
| Collision with an obstacle | -100 |
| Entering a restricted area | -50 |
| Unnecessary waiting | -2 |

### Mathematical Representation

The reward function can be represented as:

**R(s, a, s') =**

- +100 for reaching the destination.
- +5 for making progress towards the destination.
- -1 for a normal movement step.
- -100 for collision.
- -50 for entering a restricted area.
- -2 for unnecessary waiting.

The robot should select actions that maximise the cumulative reward while avoiding unsafe movements.

## 6. Python Simulation for Obstacle Avoidance

A basic Python simulation is developed using a grid environment.

The program uses a path-searching method to find a safe route from the starting position to the destination.

During the simulation, a dynamic obstacle suddenly appears in the robot's planned path. The robot detects the obstacle, updates the blocked cells and calculates an alternative route.

The simulation demonstrates how the robot can respond to changes in the warehouse environment.

The Python implementation is provided separately in `task10_obstacle_avoidance.py`.

## 7. Response When a Dynamic Obstacle Suddenly Appears

Consider a robot moving through a warehouse aisle towards a delivery location.

Initially, the robot identifies a safe path and starts moving towards the destination.

Suddenly, another robot or a worker enters the planned path.

The robot responds as follows:

1. The robot detects the newly appeared obstacle using its sensors.
2. It updates the current environment information.
3. It identifies that the planned path is blocked.
4. It stops or avoids the occupied cell.
5. It searches for an alternative safe route.
6. It continues moving towards the destination.
7. It receives rewards for safe movement and successful arrival.

### Analysis

The robot should not continue moving through the blocked path because this may cause a collision.

Instead, it should update its state and select a safe alternative action.

This process improves navigation safety and helps the robot adapt to changing warehouse conditions.

## 8. Comparison Between Rule-Based and RL-Based Obstacle Avoidance

| Comparison Factor | Rule-Based Obstacle Avoidance | RL-Based Obstacle Avoidance |
|---|---|---|
| Decision-Making | Uses predefined rules. | Learns actions through rewards and experience. |
| Learning | Does not automatically learn from experience. | Improves its policy through learning. |
| Flexibility | Suitable for simple and predictable conditions. | Can adapt its decisions based on learned experience. |
| Obstacle Detection | Uses predefined obstacle-checking conditions. | Uses observed state information to select actions. |
| Decision Strategy | Follows fixed instructions such as turning left when blocked. | Selects actions based on its learned policy. |
| Complexity | Simple to develop. | Requires training and reward design. |
| Performance | Effective in predictable environments. | Can improve with sufficient training and suitable observations. |

### Rule-Based Example

If an obstacle is detected in front of the robot, it checks the left and right sides. It selects a safe direction according to predefined rules.

### RL-Based Example

The robot learns from previous navigation experiences. It receives positive rewards for safe movement and negative rewards for collisions. Over time, it learns to select actions that provide higher cumulative rewards.

### Analysis

Rule-based navigation is simple and easy to implement, but it depends on predefined instructions.

RL-based navigation can improve through experience and adapt its decisions according to the observed state and reward feedback. However, it requires suitable training and careful safety design.

## 9. Advantages of Dynamic Obstacle Avoidance

1. Helps prevent collisions with moving objects.
2. Improves warehouse robot safety.
3. Allows the robot to respond to unexpected obstacles.
4. Supports alternative route selection.
5. Reduces unnecessary delays.
6. Improves navigation efficiency.
7. Supports autonomous warehouse operations.

## 10. Limitations and Improvements

### Limitations

1. Dynamic obstacles may move unpredictably.
2. Sensor information may contain errors.
3. A newly blocked path may require additional route calculations.
4. The basic grid simulation does not represent all real-world warehouse conditions.
5. The simulation does not train a complete RL agent.

### Possible Improvements

1. Use real-time sensors to detect moving obstacles.
2. Introduce more advanced path-planning algorithms.
3. Use Deep Reinforcement Learning for complex navigation environments.
4. Include robot speed and direction in the state representation.
5. Add collision-prevention mechanisms.
6. Test the system with multiple moving obstacles.

## 11. Conclusion

Dynamic obstacle avoidance is an important requirement for autonomous warehouse robot navigation. The robot must identify static and moving obstacles and select a safe path to reach its destination.

The proposed grid-world model represents the robot's position, destination and obstacles. A reward function encourages successful delivery and safe movement while penalising collisions.

The Python simulation demonstrates how a robot can detect a suddenly appearing obstacle and calculate an alternative route. The comparison also shows that rule-based navigation uses fixed instructions, whereas RL-based navigation can improve its decisions through experience and rewards.

Therefore, dynamic obstacle avoidance helps improve the safety, flexibility and efficiency of autonomous warehouse navigation systems.
