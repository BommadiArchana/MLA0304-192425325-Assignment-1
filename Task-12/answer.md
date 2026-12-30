# TASK 1 – ANALYSE THE REINFORCEMENT LEARNING FRAMEWORK FOR WAREHOUSE ROBOT NAVIGATION

## 1. Introduction

Reinforcement Learning (RL) is a type of Machine Learning in which an agent learns how to make decisions by interacting with its environment. The agent performs actions and receives rewards or penalties based on its performance. Through repeated interactions, the agent learns the best actions to achieve its goal.

In this project, an autonomous mobile robot operates in a warehouse environment. Its main objective is to navigate safely, avoid obstacles, collect goods and deliver them to the correct destinations. Reinforcement Learning helps the robot learn an efficient navigation strategy.

## 2. Identification of the Five Major Elements of Reinforcement Learning

The five major elements of Reinforcement Learning are Agent, Environment, State, Action and Reward.

| RL Element | Description in Warehouse Robot Navigation |
|---|---|
| Agent | The autonomous mobile robot that makes decisions and learns how to navigate. |
| Environment | The warehouse containing shelves, aisles, obstacles, workers, other robots and delivery locations. |
| State | The current situation of the robot, including its position, destination, battery level and nearby obstacles. |
| Action | The movements or decisions performed by the robot, such as moving forward, backward, left, right or waiting. |
| Reward | Positive or negative feedback received by the robot based on its actions and navigation performance. |

## 3. Explanation of Robot Interaction with the Warehouse Environment

The robot interacts with the warehouse environment through continuous observation and decision-making.

The interaction takes place through the following steps:

1. The robot observes its current position and surroundings using sensors.
2. It identifies obstacles, shelves, workers and the destination.
3. The robot determines its current state based on the available information.
4. It selects a suitable action to move towards the destination.
5. The robot performs the selected action in the warehouse.
6. It receives a reward or penalty based on the result of the action.
7. The robot uses this feedback to improve its future decisions.

By repeating this process, the robot learns to navigate efficiently while avoiding collisions and unnecessary movements.

## 4. Identification of State Variables

State variables provide information about the robot's current situation in the warehouse. These variables help the agent select suitable actions.

| State Variable | Description |
|---|---|
| Robot Position | Indicates the current location of the robot in the warehouse. |
| Obstacle Location | Identifies the position of shelves, boxes, walls and other obstacles. |
| Battery Level | Shows the remaining battery power available for robot movement. |
| Destination | Specifies the location where the robot must collect or deliver goods. |
| Aisle Condition | Indicates whether the path is free, blocked or occupied. |
| Nearby Workers and Robots | Provides information about people and other robots near the moving robot. |

These state variables help the robot understand its surroundings and choose a safe path towards its destination.

## 5. Possible Actions of the Warehouse Robot

The robot can perform different actions depending on its current state and surroundings.

| Action | Description |
|---|---|
| Move Forward | Moves the robot towards the front direction. |
| Move Backward | Moves the robot in the opposite direction. |
| Move Left | Changes the robot's direction towards the left. |
| Move Right | Changes the robot's direction towards the right. |
| Wait | Stops temporarily when an obstacle or another robot blocks the path. |
| Recharge | Moves to a charging station or starts the charging process when necessary. |

These actions allow the robot to move safely, avoid obstacles and complete delivery tasks.

## 6. Design of a Suitable Reward Function

A reward function provides feedback to the robot for its actions. It encourages the robot to reach its destination safely and efficiently.

The following reward values are proposed for warehouse navigation:

| Robot Action or Event | Reward Value | Explanation |
|---|---:|---|
| Reaching the destination safely | +100 | Encourages successful delivery. |
| Moving closer to the destination
