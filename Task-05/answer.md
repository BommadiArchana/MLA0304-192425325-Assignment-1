# TASK 5 – APPLY BELLMAN EXPECTATION AND OPTIMALITY EQUATIONS

## 1. Introduction

The Bellman equations are important mathematical concepts in Reinforcement Learning. They describe the relationship between the value of a current state and the expected values of future states.

In an autonomous warehouse, a robot must select the best navigation route while considering immediate rewards, future rewards and possible obstacles. Bellman equations help the robot evaluate different actions and improve its navigation decisions.

There are two important Bellman equations:

1. Bellman Expectation Equation.
2. Bellman Optimality Equation.

## 2. Bellman Expectation Equation

The Bellman expectation equation calculates the expected value of a state when the robot follows a particular policy.

It considers the immediate reward received by the robot and the discounted value of the next state.

**Mathematical Representation:**

Vπ(s) = Σₐ π(a|s) Σₛ′ P(s′|s,a) [R(s,a,s′) + γVπ(s′)]

Where:

- Vπ(s) = Expected value of the current state.
- π(a|s) = Probability of selecting an action.
- P(s′|s,a) = Probability of reaching the next state.
- R(s,a,s′) = Immediate reward received.
- γ = Discount factor.
- Vπ(s′) = Value of the next state.

### Warehouse Robot Example

Consider a robot moving through a warehouse aisle.

The robot follows a fixed navigation policy and selects an action to move towards its destination. Depending on the environment, it may reach a clear aisle, encounter an obstacle or remain in its current position.

The Bellman expectation equation calculates the average expected return by considering the possible outcomes and their probabilities.

Thus, it helps evaluate how beneficial the current navigation policy is.

## 3. Bellman Optimality Equation

The Bellman optimality equation calculates the maximum expected return that the robot can obtain by selecting the best possible action in each state.

**Mathematical Representation:**

V*(s) = maxₐ Σₛ′ P(s′|s,a) [R(s,a,s′) + γV*(s′)]

Where:

- V*(s) = Optimal value of the current state.
- maxₐ = Selects the action with the highest expected value.
- P(s′|s,a) = Transition probability.
- R(s,a,s′) = Immediate reward.
- γ = Discount factor.
- V*(s′) = Optimal value of the next state.

### Warehouse Robot Example

Suppose a warehouse robot has two possible routes to reach its destination.

- Route A: A wide and less congested aisle.
- Route B: A narrow aisle with possible obstacles.

The robot calculates the expected rewards of both routes and selects the route that provides the highest expected return.

Therefore, the Bellman optimality equation helps the robot identify the best navigation strategy.

## 4. Role of Transition Probabilities, Immediate Rewards and Discount Factor

The Bellman equations use three important components for decision-making.

| Component | Meaning | Role in Warehouse Navigation |
|---|---|---|
| Transition Probability | Probability of moving from the current state to a particular next state. | Estimates the possibility of reaching a clear aisle or encountering an obstacle. |
| Immediate Reward | Reward or penalty received after performing an action. | Gives positive rewards for safe movement and penalties for collisions. |
| Discount Factor (γ) | Determines the importance of future rewards. | Helps the robot consider long-term navigation efficiency and safety. |
| Policy | Strategy used to select an action. | Determines which movement action the robot performs. |

### Importance of These Components

1. Transition probabilities help the robot understand uncertain movement outcomes.
2. Immediate rewards provide feedback about the result of an action.
3. The discount factor helps balance immediate and future rewards.
4. The policy guides the robot in selecting suitable actions.

Together, these components help the robot make better navigation decisions.

## 5. Numerical Exercise – Expected One-Step Return

### Given Information

A robot has two possible next states with the following probabilities and rewards.

| Next State | Transition Probability | Immediate Reward | Next-State Value |
|---|---:|---:|---:|
| State 1 | 0.6 | +10 | 0 |
| State 2 | 0.4 | -5 | 0 |

Discount Factor:

γ = 0.9

### Formula

Expected Return:

G = Σᵢ pᵢ [rᵢ + γV(sᵢ)]

### Substitution

G = 0.6 [10 + 0.9(0)] + 0.4 [-5 + 0.9(0)]

G = 0.6(10) + 0.4(-5)

G = 6 - 2

**G = +4**

### Result

The expected one-step return is **+4**.

### Interpretation

The robot has a 60% probability of receiving a positive reward of +10 and a 40% probability of receiving a penalty of -5.

The calculated expected return is positive because the positive outcome has a higher probability and outweighs the expected penalty.

Since both next-state values are zero, the discounted future-value terms do not contribute to this calculation.

## 6. Comparison of Two Possible Navigation Actions

Consider a robot choosing between two navigation actions.

- Action A: Move through a wide aisle.
- Action B: Move through a narrow aisle.

The following values are assumed for illustration.

| Navigation Action | Positive Outcome Probability | Positive Reward | Negative Outcome Probability | Negative Reward |
|---|---:|---:|---:|---:|
| Action A – Wide Aisle | 0.8 | +8 | 0.2 | -2 |
| Action B – Narrow Aisle | 0.5 | +10 | 0.5 | -4 |

### Calculation for Action A

Expected Return = 0.8(8) + 0.2(-2)

= 6.4 - 0.4

**Expected Return = 6.0**

### Calculation for Action B

Expected Return = 0.5(10) + 0.5(-4)

= 5 - 2

**Expected Return = 3.0**

### Comparison Table

| Action | Expected Return |
|---|---:|
| Action A – Wide Aisle | 6.0 |
| Action B – Narrow Aisle | 3.0 |

### Analysis

Action A provides an expected return of 6.0, whereas Action B provides an expected return of 3.0.

Since 6.0 is greater than 3.0, the robot should select **Action A – Wide Aisle**.

The wide aisle provides a better expected return and is preferred under the assumed probabilities and rewards.

## 7. How Bellman Equations Help Identify an Optimal Navigation Strategy

Bellman equations help the warehouse robot select suitable navigation actions through the following process:

1. The robot observes its current position and surrounding environment.
2. It identifies the available navigation actions.
3. It estimates the transition probabilities for possible next states.
4. It calculates the immediate rewards for each action.
5. It considers the discounted future values.
6. It compares the expected returns of different actions.
7. It selects the action with the highest expected value.

By repeating this process, the robot can improve its navigation decisions and learn an effective strategy.

## 8. Advantages of Bellman Equations in Warehouse Navigation

- Help calculate expected future rewards.
- Support comparison of different navigation routes.
- Help the robot select actions with higher expected returns.
- Consider uncertainty through transition probabilities.
- Balance immediate and future rewards.
- Support policy evaluation and policy improvement.
- Improve safe and efficient warehouse navigation.

## 9. Conclusion

Bellman expectation and optimality equations are important mathematical tools in Reinforcement Learning. The Bellman expectation equation evaluates the expected value of a state under a particular policy, whereas the Bellman optimality equation identifies the maximum expected value by selecting the best action.

The numerical exercise gives an expected one-step return of +4. The comparison of two navigation actions shows that the wide aisle provides a higher expected return of 6.0 compared with 3.0 for the narrow aisle.

Therefore, Bellman equations help an autonomous warehouse robot evaluate possible outcomes, consider future rewards and select safer and more efficient navigation strategies.
