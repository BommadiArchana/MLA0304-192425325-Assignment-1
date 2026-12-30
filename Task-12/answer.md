# TASK 12 – EVALUATE AND SELECT THE OPTIMAL REINFORCEMENT LEARNING NAVIGATION STRATEGY

## 1. Introduction

An autonomous warehouse robot requires an effective navigation strategy to move safely between storage locations and delivery destinations. Different algorithms can be used to select the robot's movement actions.

The main objective of this task is to compare rule-based navigation, greedy selection, epsilon-greedy, Upper Confidence Bound (UCB) and MDP-based Reinforcement Learning.

The algorithms are evaluated based on their average reward, navigation success rate, travel distance and obstacle avoidance.

The final aim is to recommend a suitable navigation strategy for a dynamic warehouse environment.

## 2. Navigation Algorithms Considered

Five navigation approaches are considered.

### 2.1 Rule-Based Navigation

Rule-based navigation uses predefined instructions to control robot movement.

For example, if an obstacle is detected in front of the robot, it may turn left or right according to a fixed rule.

**Advantages:**
- Simple to implement.
- Easy to understand and debug.
- Suitable for predictable environments.

**Limitations:**
- Does not learn automatically from experience.
- May not respond effectively to unexpected situations.
- Depends on predefined instructions.

### 2.2 Greedy Selection

Greedy selection chooses the action that appears to provide the highest immediate reward.

For example, the robot may select the movement that reduces its distance to the destination.

**Advantages:**
- Simple action selection.
- Requires less computation.
- Can provide quick decisions.

**Limitations:**
- Considers immediate rewards rather than long-term consequences.
- May enter a dead end.
- May not select the safest route.

### 2.3 Epsilon-Greedy Algorithm

Epsilon-greedy balances exploration and exploitation.

- Exploration: Selects a random action to discover alternatives.
- Exploitation: Selects the action with the highest estimated reward.

The probability of exploration is represented by epsilon.

For ε = 0.1:

Exploration = 10%

Exploitation = 90%

**Advantages:**
- Simple to implement.
- Balances exploration and exploitation.
- Learns from repeated reward observations.

**Limitations:**
- Random exploration may select unsuitable actions.
- A fixed epsilon value may not be suitable for every situation.
- Requires repeated trials to estimate rewards.

### 2.4 Upper Confidence Bound Algorithm

UCB selects actions using their estimated average reward and an exploration bonus.

The formula is:

**UCB(a) = Q(a) + √[2 ln(t) / N(a)]**

Where:
- Q(a) = Estimated average reward.
- t = Total number of selections.
- N(a) = Number of times the action has been selected.

**Advantages:**
- Balances exploration and exploitation.
- Encourages testing less-selected actions.
- Uses uncertainty when selecting actions.

**Limitations:**
- Requires confidence-score calculations.
- Initial exploration is necessary.
- May be less suitable when reward distributions change rapidly.

### 2.5 MDP-Based Reinforcement Learning

MDP-based Reinforcement Learning models the robot's navigation problem using states, actions, transition probabilities and rewards.

The robot learns a policy that considers the current state and expected future rewards.

**Advantages:**
- Considers long-term consequences.
- Learns from interaction with the environment.
- Can adapt its policy through training.
- Suitable for complex decision-making problems.

**Limitations:**
- Requires suitable state and reward design.
- Training can require significant time.
- Large state spaces may increase computational requirements.
- Safety mechanisms are necessary during exploration.

## 3. Comparative Analysis of Navigation Algorithms

| Algorithm | Decision-Making Method | Learning Ability | Exploration |
|---|---|---|---|
| Rule-Based | Predefined instructions | No automatic learning | No |
| Greedy | Highest immediate reward | Limited | No deliberate exploration |
| Epsilon-Greedy | Random or best-known action | Learns reward estimates | Random exploration |
| UCB | Reward estimate plus confidence bonus | Learns reward estimates | Confidence-based |
| MDP-Based RL | State, action and future reward | Learns a navigation policy | Depends on policy |

## 4. Experimental Comparison of Average Rewards

A stochastic simulation is used to compare four reward-based strategies: rule-like selection, greedy selection, epsilon-greedy and UCB-like selection.

The following average rewards were obtained in the recorded simulation:

| Algorithm | Average Reward |
|---|---:|
| Rule-Like | 1.508 |
| Greedy | 2.291 |
| Epsilon-Greedy | 2.830 |
| UCB-Like | 2.940 |

### Analysis

- Rule-like selection achieved an average reward of 1.508.
- Greedy selection achieved an average reward of 2.291.
- Epsilon-greedy achieved an average reward of 2.830.
- UCB-like selection achieved the highest average reward of 2.940.

The UCB-like method performed best in this particular reward simulation because it balances estimated reward and uncertainty.

**Important:** These values are stochastic simulation results for a simplified Bandit-level comparison. They are not measured warehouse navigation results.

## 5. Evaluation Using Navigation Performance Measures

The algorithms should also be evaluated using the following navigation performance measures.

| Performance Measure | Meaning | Desired Performance |
|---|---|---|
| Average Reward | Average reward received by the robot. | Higher |
| Navigation Success Rate | Percentage of episodes reaching the destination. | Higher |
| Travel Distance | Total movement steps required to reach the destination. | Lower |
| Obstacle Avoidance | Ability to avoid collisions with obstacles. | Fewer collisions |

### 5.1 Average Reward

Average reward indicates the quality of the decisions made by the robot.

**Average Reward = Total Cumulative Reward / Number of Episodes**

A higher average reward indicates better performance under the selected reward function.

### 5.2 Navigation Success Rate

Navigation success rate measures the percentage of successful destination arrivals.

**Success Rate = (Successful Episodes / Total Episodes) × 100**

For example, if the robot reaches the destination in 90 out of 100 episodes:

Success Rate = (90 / 100) × 100

**Success Rate = 90%**

### 5.3 Travel Distance

Travel distance represents the number of movement steps taken by the robot to reach the destination.

**Travel Distance = Total Movement Steps**

A shorter travel distance indicates more efficient navigation when safety is maintained.

### 5.4 Obstacle Avoidance

Obstacle avoidance measures the robot's ability to prevent collisions with shelves, workers and other robots.

A suitable navigation system should minimise collisions and avoid entering occupied cells.

**Note:** The recorded Bandit experiment reports average reward only. Navigation success rate, travel distance and collision rate must be collected from a common grid-navigation experiment before numerical comparisons can be claimed.

## 6. Advantages and Limitations of the Algorithms

| Algorithm | Main Advantage | Main Limitation |
|---|---|---|
| Rule-Based | Simple and predictable | Cannot learn new behaviour automatically |
| Greedy | Fast decision-making | May ignore future consequences |
| Epsilon-Greedy | Balances exploration and exploitation | Random exploration can be inefficient |
| UCB | Uses uncertainty to guide exploration | Requires additional calculations |
| MDP-Based RL | Learns long-term navigation decisions | Requires training and suitable state design |

## 7. Recommended Navigation Strategy

For a dynamic warehouse environment, an **MDP-based Reinforcement Learning navigation policy with a safety-constrained action filter** is recommended.

The reasons are:

1. MDP represents the robot's states, actions, rewards and state transitions.
2. Reinforcement Learning helps the robot improve its navigation policy through experience.
3. The robot can consider future rewards rather than only immediate rewards.
4. A safety filter prevents clearly unsafe actions during navigation.
5. Epsilon-greedy or UCB can be used at a higher level to compare alternative route strategies.
6. The system can be evaluated and improved through repeated simulation experiments.

UCB is useful when comparing a small number of relatively stable navigation strategies. Epsilon-greedy is simpler to implement and tune.

No single algorithm is guaranteed to perform best in every warehouse environment. The recommendation should be validated through repeated experiments using the same warehouse layouts and evaluation conditions.

## 8. Suggested Performance Graphs

The following graphs can be generated using Python:

1. Average reward comparison between algorithms.
2. Navigation success rate comparison.
3. Average travel distance comparison.
4. Obstacle collision comparison.

These graphs make it easier to identify the strengths and weaknesses of each navigation approach.

## 9. Conclusion

This task compared rule-based navigation, greedy selection, epsilon-greedy, UCB and MDP-based Reinforcement Learning.

In the recorded stochastic reward simulation, UCB-like selection achieved the highest average reward of 2.940, followed by epsilon-greedy with 2.830, greedy with 2.291 and rule-like selection with 1.508.

For dynamic warehouse navigation, MDP-based Reinforcement Learning with a safety-constrained action filter is recommended because it can learn long-term navigation decisions while preventing clearly unsafe movements.

The final algorithm should be selected based on repeated experiments measuring average reward, navigation success rate, travel distance and obstacle avoidance. This provides a more reliable evaluation of warehouse navigation performance.
