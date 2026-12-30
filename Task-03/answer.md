# TASK 3 – DESIGN DETERMINISTIC AND STOCHASTIC POLICIES

## 1. Introduction

In Reinforcement Learning, a policy is a strategy used by an agent to select actions based on its current state. It defines how an agent makes decisions while interacting with the environment.

In the warehouse robot navigation system, the robot uses a policy to decide whether to move forward, backward, left, right, wait or recharge. The main objective is to reach the destination safely, avoid obstacles and reduce unnecessary movement.

There are two important types of policies in Reinforcement Learning:

1. Deterministic Policy
2. Stochastic Policy

## 2. Definition of Policy π(a|s)

A policy is represented mathematically as:

**π(a|s)**

Where:

- π represents the policy.
- a represents the action selected by the agent.
- s represents the current state of the environment.

The policy determines which action the robot should perform in a particular state.

For example, if the robot detects a clear path in front of it, the policy may instruct the robot to move forward. If an obstacle is detected, it may select another direction.

## 3. Deterministic Policy

A deterministic policy selects exactly one action for a given state. The same state always produces the same action.

Mathematically:

**a = π(s)**

### Warehouse Robot Example

Consider a robot moving towards a delivery destination.

The robot follows these rules:

- If the destination is ahead, move forward.
- If an obstacle is ahead and the left path is clear, move left.
- If the left path is blocked but the right path is clear, move right.
- If all paths are blocked, wait.
- If the battery is low, move towards the charging station.

### Deterministic Policy Table

| Current State | Selected Action |
|---|---|
| Clear path ahead | Move Forward |
| Obstacle ahead, left path clear | Move Left |
| Left path blocked, right path clear | Move Right |
| All paths blocked | Wait |
| Low battery level | Recharge |

### Explanation

The deterministic policy makes decisions based on fixed rules. For example, whenever the robot detects a clear path ahead, it always selects the forward movement action.

This policy is simple and predictable because the same state always produces the same action.

## 4. Stochastic Policy

A stochastic policy selects actions according to a probability distribution. It allows the agent to select different actions for the same state based on assigned probabilities.

Mathematically:

**π(a|s) = P(A = a | S = s)**

Where:

- P represents probability.
- A represents the selected action.
- S represents the current state.

### Warehouse Robot Example

Consider a robot in a clear warehouse aisle. It can select different movement actions depending on the assigned probabilities.

### Stochastic Policy Table

Assume the robot is in a clear aisle and has the following action probabilities:

| Possible Action | Probability |
|---|---:|
| Move Forward | 0.60 |
| Move Left | 0.20 |
| Move Right | 0.15 |
| Wait | 0.05 |
| **Total** | **1.00** |

### Probability Calculation

Total Probability = 0.60 + 0.20 + 0.15 + 0.05

**Total Probability = 1.00**

**Total Probability = 100%**

### Explanation

- There is a 60% probability of moving forward.
- There is a 20% probability of moving left.
- There is a 15% probability of moving right.
- There is a 5% probability of waiting.

The robot selects an action according to these probabilities. This provides flexibility and allows the robot to explore different movement options.

*Note: These probabilities are illustrative assumptions for explaining the stochastic policy.*

## 5. Design of a Deterministic Policy for Robot Navigation

The deterministic policy can be designed using simple navigation rules.

**Algorithm:**

1. Observe the current robot position.
2. Identify the destination.
3. Check the surrounding obstacles.
4. If the forward path is clear, move forward.
5. Otherwise, check the left and right paths.
6. Select the first available safe direction according to the defined rules.
7. If no safe path is available, wait.
8. Repeat the process until the destination is reached.

### Example

Assume the robot is at position A and the destination is at position B.

If the forward path is clear, the robot selects Move Forward. If an obstacle blocks the forward path, the robot selects another safe direction.

Thus, the robot follows a fixed decision-making strategy.

## 6. Development of a Stochastic Policy

A stochastic policy assigns probabilities to available actions based on the current state.

Consider the following example:

The robot is moving through a warehouse aisle and must select one of four actions.

| Action | Probability | Percentage |
|---|---:|---:|
| Move Forward | 0.60 | 60% |
| Move Left | 0.20 | 20% |
| Move Right | 0.15 | 15% |
| Wait | 0.05 | 5% |
| **Total** | **1.00** | **100%** |

The probability distribution helps the robot consider multiple actions instead of always selecting the same action.

For safe navigation, actions that cause collisions or enter restricted areas must be excluded or assigned zero probability.

## 7. Comparison Between Deterministic and Stochastic Policies

| Comparison Factor | Deterministic Policy | Stochastic Policy |
|---|---|---|
| Action Selection | Selects one fixed action for a state. | Selects actions using probabilities. |
| Decision-Making | Predictable and fixed. | Flexible and probabilistic. |
| Exploration | Limited exploration. | Supports exploration of different actions. |
| Complexity | Simple to design and implement. | Requires probability calculation. |
| Adaptability | Less flexible in changing situations. | Can consider different actions in uncertain situations. |
| Example | Always moves forward when the path is clear. | Has a 60% probability of moving forward and 20% probability of moving left. |
| Main Advantage | Simple and predictable navigation. | Provides flexibility and exploration. |
| Main Limitation | May repeatedly select the same action. | May select a less suitable action due to randomness. |

## 8. Advantages and Limitations of Both Policies

### Advantages of Deterministic Policy

1. Easy to understand and implement.
2. Produces predictable navigation decisions.
3. Requires less computational complexity.
4. Suitable for simple and stable warehouse environments.
5. Makes robot behaviour easier to monitor.

### Limitations of Deterministic Policy

1. Has limited exploration capability.
2. May not adapt effectively to unexpected obstacles.
3. Can repeatedly select the same action.
4. May not perform well in highly dynamic environments.

### Advantages of Stochastic Policy

1. Provides flexibility in action selection.
2. Supports exploration of different navigation routes.
3. Helps the robot handle uncertain situations.
4. Reduces dependence on a single fixed action.
5. Can improve navigation through learning and feedback.

### Limitations of Stochastic Policy

1. Requires probability calculations.
2. May sometimes select a less effective action.
3. Can produce unpredictable movement.
4. Requires careful probability adjustment for safe navigation.

## 9. Improvement of Policies Through Environmental Feedback

A policy can be improved through continuous interaction with the warehouse environment.

The robot observes the environment, performs an action and receives a reward or penalty based on the result.

The improvement process includes:

1. The robot observes its current state.
2. It selects an action using its existing policy.
3. It performs the selected action.
4. The environment provides a new state and reward.
5. The robot evaluates the result of its action.
6. It updates its policy based on the received feedback.
7. The process repeats to improve future decisions.

### Example

If the robot receives a positive reward for reaching the destination safely, it learns to prefer the successful navigation action.

If it receives a negative reward for hitting an obstacle, it learns to avoid that movement in similar situations.

Through repeated learning, the robot can improve its navigation policy and make better decisions.

## 10. Importance of Policies in Warehouse Navigation

- Policies help the robot select suitable movement actions.
- They improve decision-making during navigation.
- They help the robot avoid obstacles.
- They support efficient route selection.
- They reduce unnecessary movements and delays.
- They allow the robot to learn from environmental feedback.
- They improve safe and reliable warehouse operations.

## 11. Conclusion

Deterministic and stochastic policies are important decision-making strategies in Reinforcement Learning. A deterministic policy selects one fixed action for a particular state, whereas a stochastic policy selects actions according to assigned probabilities.

In warehouse robot navigation, deterministic policies provide simple and predictable movement, while stochastic policies offer flexibility and support exploration. Both approaches have advantages and limitations depending on the environment and navigation requirements.

By using environmental feedback and rewards, the robot can continuously improve its policy and learn to select safer and more efficient actions. Therefore, policies play an important role in developing intelligent autonomous warehouse navigation systems.
