# TASK 2 – FORMULATE THE MARKOV DECISION PROCESS (MDP)

## 1. Introduction

A Markov Decision Process (MDP) is a mathematical framework used in Reinforcement Learning to model decision-making problems. It helps an agent select suitable actions based on the current state and the expected rewards.

In this project, an autonomous warehouse robot must navigate through different aisles, avoid obstacles, manage its battery and reach the required destination safely. The MDP model helps the robot make effective navigation decisions by considering possible states, actions, transition probabilities and rewards.

## 2. Definition of the MDP Tuple (S, A, P, R, γ)

The Markov Decision Process is represented by the tuple:

**MDP = (S, A, P, R, γ)**

The five components are explained below.

| Component | Meaning | Warehouse Robot Example |
|---|---|---|
| S – State | Set of all possible states of the environment. | Robot position, obstacle condition, battery level and destination. |
| A – Action | Set of actions available to the agent. | Move forward, backward, left, right, wait and recharge. |
| P – Transition Probability | Probability of moving from one state to another after performing an action. | Probability of reaching the next cell safely after moving forward. |
| R – Reward | Feedback received after performing an action and reaching a new state. | Positive reward for reaching the destination and negative reward for collisions. |
| γ – Discount Factor | Determines the importance of future rewards compared with immediate rewards. | Helps the robot consider future safety and navigation efficiency. |

## 3. Construction of Sample State Space

The state space represents all possible navigation conditions of the warehouse robot. The robot observes its current condition and selects an appropriate action.

The following sample state space contains six navigation conditions.

| State | Navigation Condition | Description |
|---|---|---|
| S1 | Starting Position | The robot is at its initial location in the warehouse. |
| S2 | Clear Aisle | The robot is moving through an aisle without obstacles. |
| S3 | Obstacle Nearby | An obstacle is detected in front of the robot. |
| S4 | Congested Aisle | Other robots or workers are blocking the pathway. |
| S5 | Low Battery | The robot has insufficient battery power and needs charging. |
| S6 | Destination Reached | The robot successfully reaches the required delivery location. |

These states help the robot understand the warehouse situation and select suitable navigation actions.

## 4. Identification of Possible Robot Movement Actions

The robot can perform different actions depending on its current state.

| Action | Description |
|---|---|
| Move Forward | Moves the robot towards the front direction. |
| Move Backward | Moves the robot in the opposite direction. |
| Move Left | Moves the robot towards the left side. |
| Move Right | Moves the robot towards the right side. |
| Wait | Temporarily stops the robot when the path is blocked. |
| Recharge | Moves the robot to a charging station or performs battery charging. |

These actions allow the robot to navigate through the warehouse, avoid obstacles and reach the destination safely.

## 5. Transition Probability Table

Transition probability represents the likelihood of moving from the current state to another state after performing an action.

Consider the robot in **S2 – Clear Aisle**. The robot selects the action **Move Forward**.

The following table shows an illustrative transition-probability model.

| Current State | Action | Next State | Transition Probability |
|---|---|---|---:|
| S2 – Clear Aisle | Move Forward | S6 – Destination Reached | 0.70 |
| S2 – Clear Aisle | Move Forward | S2 – Clear Aisle | 0.20 |
| S2 – Clear Aisle | Move Forward | S3 – Obstacle Nearby | 0.10 |
| | | **Total** | **1.00** |

### Explanation

- There is a 70% probability that the robot successfully moves towards and reaches its destination.
- There is a 20% probability that the robot remains in the clear aisle.
- There is a 10% probability that the robot encounters an obstacle.

### Calculation

Total Transition Probability:

P = 0.70 + 0.20 + 0.10

**P = 1.00 = 100%**

Therefore, the total transition probability is 1.00, which represents all possible outcomes of the selected action.

*Note: These are assumed illustrative probabilities for the MDP model, not experimentally measured values.*

## 6. Explanation of the Markov Property

The Markov property states that the next state depends only on the current state and the action performed, rather than the complete history of previous states and actions.

It can be represented mathematically as:

**P(Sₜ₊₁ | Sₜ, Aₜ, Sₜ₋₁, ...) = P(Sₜ₊₁ | Sₜ, Aₜ)**

### Warehouse Navigation Example

Consider a robot moving through a clear warehouse aisle.

- Current state: S2 – Clear Aisle.
- Selected action: Move Forward.
- Possible next state: S6 – Destination Reached.

According to the Markov property, the probability of reaching the next state depends on the robot's current condition and selected action.

The robot does not need the complete history of its previous movements if the current state contains all the necessary information about its position and surroundings.

Thus, the Markov property simplifies decision-making and helps the robot select suitable actions based on its current situation.

## 7. Importance of the Discount Factor (γ)

The discount factor, represented by γ (gamma), determines how much importance the robot gives to future rewards.

Its value lies between 0 and 1.

**0 ≤ γ ≤ 1**

The discounted return is represented as:

**Gₜ = Rₜ₊₁ + γRₜ₊₂ + γ²Rₜ₊₃ + ...**

Where:

- Gₜ = Total discounted future reward.
- R = Reward received at each step.
- γ = Discount factor.

### Example

Assume the robot receives the following rewards:

- Immediate reward = +10
- Future reward = +20
- Discount factor γ = 0.9

Calculation:

Gₜ = 10 + (0.9 × 20)

Gₜ = 10 + 18

**Gₜ = 28**

Therefore, the total discounted reward is 28.

### Importance of Different Discount Factor Values

| Discount Factor | Importance | Effect on Robot |
|---|---|---|
| γ = 0 | Only immediate rewards are considered. | The robot focuses on immediate outcomes. |
| γ = 0.5 | Future rewards receive moderate importance. | The robot considers both immediate and future rewards. |
| γ = 0.9 | Future rewards receive high importance. | The robot considers long-term safety and efficiency. |
| γ = 1 | Future rewards are not discounted. | All future rewards receive equal discount weight. |

A higher discount factor encourages the robot to consider long-term outcomes such as safe delivery, reduced travel distance and efficient battery usage.

A lower discount factor gives more importance to immediate rewards.

For warehouse navigation, a value such as **γ = 0.9** can be used as an illustrative assumption to encourage long-term decision-making.

## 8. Advantages of Using MDP in Warehouse Robot Navigation

1. Provides a mathematical model for robot decision-making.
2. Helps identify possible navigation states and actions.
3. Supports decision-making under uncertain environmental conditions.
4. Helps the robot calculate possible outcomes using transition probabilities.
5. Encourages safe and efficient navigation through reward-based decisions.
6. Helps the robot consider both immediate and future rewards.
7. Supports the development of intelligent autonomous navigation systems.

## 9. Conclusion

The Markov Decision Process provides a systematic mathematical framework for autonomous warehouse robot navigation. The MDP tuple (S, A, P, R, γ) defines the states, actions, transition probabilities, rewards and discount factor required for decision-making.

The sample state space identifies different warehouse navigation conditions, while the transition-probability table explains the possible outcomes of robot movement. The Markov property ensures that decisions can be made using the current state and selected action. The discount factor helps the robot consider future rewards and long-term navigation performance.

Therefore, MDP is an important foundation for developing an intelligent warehouse robot that can navigate safely, avoid obstacles and reach its destination efficiently.
