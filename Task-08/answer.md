# TASK 8 – IMPLEMENT AND COMPARE UPPER CONFIDENCE BOUND (UCB) ALGORITHM

## 1. Introduction

Reinforcement Learning (RL) is a type of Machine Learning in which an agent learns to make decisions by interacting with its environment and receiving rewards or penalties.

In an autonomous warehouse, a robot must select the most effective navigation route to collect and deliver products. Initially, the robot does not know which route provides the highest reward. The Upper Confidence Bound (UCB) algorithm helps the robot identify rewarding routes by considering both estimated rewards and uncertainty.

## 2. Working Principle of the UCB Algorithm

The Upper Confidence Bound (UCB) algorithm is an action-selection method used in the Multi-Armed Bandit problem.

It balances two important activities:

- **Exploration:** Trying routes that have been selected fewer times to obtain more information.
- **Exploitation:** Selecting routes that have already provided higher average rewards.

The UCB algorithm works through the following steps:

1. Identify the available navigation routes.
2. Select every route at least once to obtain an initial reward.
3. Calculate the average reward for each route.
4. Calculate the confidence bonus for each route.
5. Add the confidence bonus to the estimated average reward.
6. Select the route with the highest UCB score.
7. Receive a reward after selecting the route.
8. Update the reward estimate and selection count.
9. Repeat the process until all trials are completed.

Routes that have been selected fewer times receive a larger exploration bonus. This encourages the robot to gather information about less-tested routes.

## 3. Mathematical Expression for UCB Action Selection

The UCB score is calculated using the following formula:

**UCBᵢ(t) = Qᵢ(t) + √[2 ln(t) / Nᵢ(t)]**

The selected action is:

**aₜ = arg maxᵢ UCBᵢ(t)**

Where:

- UCBᵢ(t) = Upper Confidence Bound score of action i.
- Qᵢ(t) = Estimated average reward of action i.
- t = Total number of action selections.
- Nᵢ(t) = Number of times action i has been selected.
- ln(t) = Natural logarithm of t.
- The square-root term represents the exploration bonus.

The first term represents exploitation, while the second term represents exploration.

A route with a higher estimated reward receives a higher exploitation score. A route with fewer selections receives a larger exploration bonus.

## 4. Navigation Strategies Used in the Simulation

Four navigation strategies are considered as the available actions of the warehouse robot.

Each route produces a normally distributed reward with a standard deviation of 1.0. The mean reward values are assumed for this simulation.

| Action | Navigation Strategy | Assumed Mean Reward |
|---|---|---:|
| Route A | Short aisle route | 1.0 |
| Route B | Alternative aisle route | 1.5 |
| Route C | Central corridor route | 2.0 |
| Route D | Optimised clear route | 2.5 |

The robot performs 1,000 action selections.

The UCB algorithm uses a confidence coefficient of 2 in its exploration term. For comparison, the epsilon-greedy algorithm uses ε = 0.1 with the same reward distributions and number of trials.

## 5. Python Implementation of the UCB Algorithm

The Python program uses NumPy to simulate the four navigation strategies.

The algorithm initially selects every route once. After that, it calculates the UCB score and selects the route with the highest score.

The reward estimates and selection counts are updated after every action.

The source code is provided separately in `task8_ucb.py`.

## 6. Experimental Results and Action-Selection Frequencies

The UCB simulation uses the following settings:

| Parameter | Value |
|---|---:|
| Number of navigation strategies | 4 |
| Total action selections | 1,000 |
| Reward standard deviation | 1.0 |
| UCB exploration coefficient | 2 |
| Random seed | 42 |

The following results are recorded for the UCB simulation.

| Navigation Strategy | Selections | Selection Frequency | Estimated Reward |
|---|---:|---:|---:|
| Route A | 5 | 0.5% | 0.376 |
| Route B | 9 | 0.9% | 1.295 |
| Route C | 28 | 2.8% | 1.857 |
| Route D | 958 | 95.8% | 2.479 |
| **Total** | **1,000** | **100%** | |

**Total cumulative reward obtained by UCB = 2440.608**

### Analysis

- Route A was selected 5 times.
- Route B was selected 9 times.
- Route C was selected 28 times.
- Route D was selected 958 times.
- Route D achieved the highest estimated reward of 2.479.

The results show that Route D was selected most frequently because it provided the highest estimated average reward.

The algorithm also tested the other routes, especially during the early learning stage.

## 7. Comparison of UCB with Epsilon-Greedy

The epsilon-greedy algorithm selects a random route with probability ε and selects the route with the highest estimated average reward with probability 1 − ε.

For this experiment, ε = 0.1.

The UCB and epsilon-greedy algorithms are compared using four navigation routes and 1,000 action selections.

### Comparative Results

| Navigation Strategy | UCB Selections | UCB Estimated Reward | Epsilon-Greedy Selections | Epsilon-Greedy Estimated Reward |
|---|---:|---:|---:|---:|
| Route A | 5 | 0.376 | 21 | 1.028 |
| Route B | 9 | 1.295 | 33 | 1.374 |
| Route C | 28 | 1.857 | 21 | 2.111 |
| Route D | 958 | 2.479 | 925 | 2.471 |

### Cumulative Reward Comparison

| Algorithm | Exploration Method | Cumulative Reward |
|---|---|---:|
| UCB | Confidence bonus favours less-tested routes. | 2440.608 |
| Epsilon-Greedy (ε = 0.1) | Random route selection with 10% probability. | 2397.197 |

### Analysis

The UCB algorithm obtained a cumulative reward of 2440.608, whereas the epsilon-greedy algorithm obtained 2397.197.

Difference:

Difference = 2440.608 − 2397.197

**Difference = 43.411**

Therefore, UCB achieved a higher cumulative reward by 43.411 in this simulated experiment.

UCB uses a confidence bonus to encourage exploration of less-tested routes. Epsilon-greedy uses random action selection with a fixed exploration probability.

These results apply to this particular simulation and do not guarantee that UCB will always outperform epsilon-greedy.

## 8. Comparison of Exploration and Exploitation

| Comparison Basis | UCB Algorithm | Epsilon-Greedy Algorithm |
|---|---|---|
| Exploration | Uses a confidence bonus. | Uses random action selection. |
| Exploitation | Considers estimated reward and confidence bonus. | Selects the best-known action with probability 1 − ε. |
| Exploration Control | Changes according to route selection counts. | Controlled by the fixed epsilon value. |
| Action Selection | Selects the route with the highest UCB score. | Selects either a random route or the best-known route. |
| Main Advantage | Directs exploration towards less-tested routes. | Simple and easy to implement. |
| Main Limitation | Requires confidence-score calculations. | May continue random exploration even when the best route is well established. |

## 9. Advantages of the UCB Algorithm

1. Balances exploration and exploitation.
2. Encourages the robot to test less-selected navigation routes.
3. Uses estimated rewards and uncertainty for action selection.
4. Helps identify routes with higher expected rewards.
5. Reduces unnecessary exploration of well-tested routes.
6. Supports decision-making in uncertain environments.
7. Can improve cumulative rewards over repeated trials.

## 10. Limitations of the UCB Algorithm

1. Requires mathematical calculations for confidence scores.
2. Initial exploration is necessary before selecting the best route.
3. Performance depends on the reward distribution and confidence formula.
4. It may not respond immediately to rapidly changing route conditions.
5. The basic Bandit model does not consider the robot's complete navigation state.

## 11. Conclusion

The Upper Confidence Bound algorithm is an effective method for balancing exploration and exploitation in a Multi-Armed Bandit problem.

In this experiment, four warehouse navigation strategies were evaluated over 1,000 action selections. Route D achieved the highest estimated reward of 2.479 and was selected 958 times.

The comparison showed that UCB achieved a cumulative reward of 2440.608, while epsilon-greedy achieved 2397.197 in the recorded simulation.

Therefore, UCB can help an autonomous warehouse robot identify rewarding navigation strategies by considering both estimated rewards and uncertainty. It provides an effective approach for improving route selection and decision-making.
