# TASK 4 – CALCULATE AND ANALYSE STATE-VALUE AND ACTION-VALUE FUNCTIONS

## 1. Introduction

In Reinforcement Learning (RL), an agent learns to make decisions by interacting with its environment and receiving rewards or penalties. Value functions estimate how beneficial a state or an action is in terms of the expected total future reward.

In an autonomous warehouse, the robot must select suitable navigation routes to collect and deliver goods. State-value and action-value functions help the robot compare different routes and choose actions that provide better rewards, safety and efficiency.

## 2. State-Value Function Vπ(s)

The state-value function represents the expected return when the robot starts in a particular state and follows a given policy thereafter.

It measures how good or beneficial a particular state is for the robot.

**Mathematical Representation:**

Vπ(s) = Eπ[Gₜ | Sₜ = s]

Where:

- Vπ(s) = State-value function.
- Eπ = Expected value under policy π.
- Gₜ = Discounted cumulative future reward.
- Sₜ = Current state of the robot.
- π = Policy followed by the robot.

### Warehouse Robot Example

Consider a robot moving through a warehouse.

- State S1: Robot is moving through a clear aisle.
- State S2: Robot is moving near a congested aisle.

The clear aisle may provide a higher value because it allows the robot to reach its destination safely with less delay.

Therefore, the state-value function helps the robot identify which navigation states are more beneficial.

## 3. Action-Value Function Qπ(s, a)

The action-value function represents the expected return when the robot starts in a particular state, performs a specific action and follows the given policy afterwards.

It measures how useful an action is in a particular state.

**Mathematical Representation:**

Qπ(s, a) = Eπ[Gₜ | Sₜ = s, Aₜ = a]

Where:

- Qπ(s, a) = Action-value function.
- Eπ = Expected value under policy π.
- Gₜ = Discounted cumulative future reward.
- Sₜ = Current state.
- Aₜ = Selected action.
- π = Policy followed by the robot.

### Warehouse Robot Example

Assume the robot is at a warehouse junction and has two possible actions:

- Action A: Move through Route A.
- Action B: Move through Route B.

The action-value function estimates the expected future reward of each route.

The robot can select the action with the higher estimated value to improve its navigation performance.

## 4. Difference Between State-Value and Action-Value Functions

| Comparison Basis | State-Value Function Vπ(s) | Action-Value Function Qπ(s, a) |
|---|---|---|
| Meaning | Evaluates the expected return from a state. | Evaluates the expected return from taking an action in a state. |
| Focus | Overall state evaluation. | Specific state-action pair evaluation. |
| Purpose | Measures how beneficial a state is. | Measures how beneficial an action is. |
| Decision Support | Helps compare different states. | Helps compare available actions. |
| Application | Evaluates clear and congested aisles. | Compares alternative navigation routes. |
| Output | Value of a state. | Value of a state-action pair. |

## 5. Numerical Calculation of State Values

Consider a warehouse robot that can move through two different navigation states.

Assume the discount factor is:

γ = 0.9

The following values are assumed for illustration.

| State | Immediate Reward | Next-State Value | Calculation | State Value |
|---|---:|---:|---|---:|
| S1 – Clear Aisle | +8 | 10 | 8 + 0.9 × 10 | 17 |
| S2 – Congested Aisle | +4 | 6 | 4 + 0.9 × 6 | 9.4 |

### Calculation for S1 – Clear Aisle

V(S1) = Immediate Reward + γ × Next-State Value

V(S1) = 8 + (0.9 × 10)

V(S1) = 8 + 9

**V(S1) = 17**

### Calculation for S2 – Congested Aisle

V(S2) = 4 + (0.9 × 6)

V(S2) = 4 + 5.4

**V(S2) = 9.4**

### Analysis

The calculated values are:

- V(S1) = 17
- V(S2) = 9.4

Since 17 is greater than 9.4, the clear aisle has a higher estimated value.

Therefore, the robot should prefer the clear aisle because it provides a better immediate reward and expected future outcome.

## 6. Example of Action-Value Comparison

Suppose the robot is at the starting state S0 and has two possible navigation routes.

The estimated action values are:

| Action | Estimated Action Value |
|---|---:|
| Route A | 15.2 |
| Route B | 11.6 |

### Calculation and Analysis

Q(S0, Route A) = 15.2

Q(S0, Route B) = 11.6

Since:

15.2 > 11.6

**Route A is the better action.**

Therefore, the robot should select Route A because it provides a higher expected future reward according to the current estimates.

## 7. How Value Functions Help Select Better Routes

Value functions help the warehouse robot make effective navigation decisions.

1. They estimate the long-term benefits of different navigation states.
2. They help compare safe, short and less congested routes.
3. Action-value functions help select the best available movement.
4. They encourage the robot to choose actions with higher expected rewards.
5. They help reduce unnecessary movement and travel delays.
6. They support improved decision-making through experience.

## 8. Importance of Future Rewards

A robot should not select a route only because it provides a high immediate reward. It must also consider future travel costs, possible congestion, collision risks and the probability of reaching the destination safely.

The discount factor γ determines the importance of future rewards.

Its value lies between 0 and 1.

**0 ≤ γ ≤ 1**

- A lower discount factor gives more importance to immediate rewards.
- A higher discount factor gives more importance to future rewards.
- A discount factor of 0.9 encourages the robot to consider long-term navigation outcomes.

For example, a slightly longer route may be better if it avoids obstacles and provides safer delivery.

## 9. Advantages of Value Functions in Warehouse Navigation

- Help evaluate different warehouse locations and navigation states.
- Support selection of better navigation routes.
- Help estimate future rewards.
- Encourage safe and efficient robot movement.
- Reduce unnecessary delays and energy consumption.
- Improve decision-making based on expected rewards.
- Support the development of intelligent autonomous navigation systems.

## 10. Conclusion

State-value and action-value functions are important concepts in Reinforcement Learning. The state-value function Vπ(s) evaluates the expected return from a particular state, whereas the action-value function Qπ(s, a) evaluates the expected return from performing a specific action in that state.

The numerical calculations show that the clear aisle has a higher state value than the congested aisle. Similarly, Route A has a higher estimated action value than Route B.

Therefore, value functions help an autonomous warehouse robot compare navigation choices, consider future rewards and select routes that improve safety, efficiency and successful delivery.
