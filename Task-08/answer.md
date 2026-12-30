# TASK 7 – IMPLEMENT MULTI-ARMED BANDIT ALGORITHMS

## 1. Introduction

Reinforcement Learning (RL) is a type of Machine Learning in which an agent learns to make decisions by interacting with an environment and receiving rewards or penalties.

In an autonomous warehouse, a robot must choose the most effective navigation route to collect and deliver products. Initially, the robot does not know which route provides the highest reward. A Multi-Armed Bandit algorithm helps the robot test different routes, estimate their rewards and identify the most effective navigation strategy.

## 2. Definition of the Multi-Armed Bandit Problem

The Multi-Armed Bandit (MAB) problem is a decision-making problem in which an agent repeatedly chooses from a set of actions called arms. Each arm provides a reward from an unknown probability distribution.

The main objective is to identify the arm that provides the highest expected reward while balancing exploration and exploitation.

The name comes from the example of a person choosing between several slot machines, each having a different reward probability.

In warehouse robot navigation, each available route acts as one arm of the Bandit problem.

## 3. Identification of Arms, Rewards and Objective

The Multi-Armed Bandit model for warehouse navigation contains the following components.

| Bandit Component | Meaning in Warehouse Navigation |
|---|---|
| Agent | Autonomous warehouse robot. |
| Arms | Four available navigation strategies: Route A, Route B, Route C and Route D. |
| Reward | Numerical score based on navigation success, time efficiency and safe movement. |
| Action | Selecting one navigation route for a trial. |
| Objective | Learn which route gives the highest expected reward and maximise the total reward. |

## 4. Design of Four Navigation Strategies

For this experiment, four navigation strategies are considered. Each strategy has a different reward distribution.

The reward distributions are simulated using normal distributions. The mean and standard deviation values are assumed for demonstrating the algorithm.

| Arm | Navigation Strategy | Reward Distribution | Expected Reward |
|---|---|---|---:|
| Route A | Short aisle route | Normal (1.0, 0.5) | 1.0 |
| Route B | Alternative aisle route | Normal (1.5, 1.0) | 1.5 |
| Route C | Central corridor route | Normal (2.0, 0.8) | 2.0 |
| Route D | Optimised clear route | Normal (2.5, 1.2) | 2.5 |

Here, the first value represents the mean reward and the second value represents the standard deviation.

Route D has the highest assumed expected reward. However, the robot must learn this through repeated selections and reward observations.

*Note: These are simulated reward distributions, not real-world measured warehouse performance.*

## 5. Epsilon-Greedy Bandit Algorithm

The epsilon-greedy algorithm is used to balance exploration and exploitation.

- Exploration: Selecting a random route to discover its reward.
- Exploitation: Selecting the route with the highest estimated average reward.

The algorithm uses an epsilon value to control exploration.

For this experiment:

**ε = 0.1**

Therefore:

Exploration = 0.1 × 100 = 10%

Exploitation = (1 − 0.1) × 100 = 90%

The algorithm follows these steps:

1. Initialise the estimated rewards of all four routes.
2. Select each route once to obtain an initial reward.
3. Generate a random number between 0 and 1.
4. If the number is less than epsilon, select a random route.
5. Otherwise, select the route with the highest estimated average reward.
6. Generate a reward from the selected route's distribution.
7. Update the selection count and average reward.
8. Repeat the process for the specified number of trials.

The estimated average reward is calculated using:

**Q(a) = Total Reward of Arm a / Number of Times Arm a is Selected**

## 6. Python Implementation and Simulation

The Python program simulates four navigation strategies using the epsilon-greedy algorithm.

The simulation performs 1000 selections with epsilon equal to 0.1. It calculates the number of selections and average reward for each route.

The Python source code is provided separately in `task7_bandit.py`.

## 7. Experimental Results

The program is executed using the following settings:

| Parameter | Value |
|---|---:|
| Number of Navigation Strategies | 4 |
| Total Trials | 1000 |
| Epsilon Value | 0.1 |
| Random Seed | 42 |
| Reward Distribution | Normal Distribution |

### Simulation Results

The following table shows the output obtained using the Python simulation.

| Navigation Strategy | Number of Selections | Average Reward |
|---|---:|---:|
| Route A – Short Aisle | 22 | 1.047 |
| Route B – Alternative Aisle | 21 | 1.435 |
| Route C – Central Corridor | 30 | 1.954 |
| Route D – Optimised Clear Route | 927 | 2.492 |
| **Total** | **1000** | |

### Overall Average Reward

The overall average reward is calculated as:

Overall Average Reward = Total Reward / Total Number of Trials

Overall Average Reward = 2421.597 / 1000

**Overall Average Reward = 2.422**

## 8. Analysis of Experimental Results

The simulation results show that Route D received the highest number of selections.

- Route A was selected 22 times and achieved an average reward of 1.047.
- Route B was selected 21 times and achieved an average reward of 1.435.
- Route C was selected 30 times and achieved an average reward of 1.954.
- Route D was selected 927 times and achieved an average reward of 2.492.

Route D achieved the highest average reward among all four strategies. After exploring the available routes, the epsilon-greedy algorithm identified Route D as the most rewarding option and selected it more frequently.

The algorithm also continued some exploration, allowing the robot to test alternative routes.

## 9. Comparison of Navigation Strategies

| Route | Expected Reward | Observed Average Reward | Performance |
|---|---:|---:|---|
| Route A | 1.0 | 1.047 | Lowest reward |
| Route B | 1.5 | 1.435 | Moderate reward |
| Route C | 2.0 | 1.954 | Good reward |
| Route D | 2.5 | 2.492 | Highest reward |

The comparison shows that Route D provides the best expected and observed average reward in this simulation.

## 10. Advantages of Multi-Armed Bandit Algorithms

1. Help identify the most rewarding navigation strategy.
2. Balance exploration and exploitation.
3. Allow the robot to learn from repeated trials.
4. Reduce repeated selection of less rewarding routes.
5. Support decision-making under uncertain reward conditions.
6. Help improve the average reward over time.

## 11. Limitations

1. The algorithm considers the reward of each route but does not fully model the robot's changing position or warehouse state.
2. A fixed epsilon value may not be suitable for every situation.
3. Random reward variations can affect the estimated average reward.
4. The simulation uses assumed reward distributions.
5. Real warehouse conditions may change because of moving obstacles, workers and other robots.

## 12. Conclusion

The Multi-Armed Bandit algorithm provides an effective method for identifying rewarding navigation strategies in warehouse robot navigation.

In this experiment, four navigation routes were simulated using different normal reward distributions. The epsilon-greedy algorithm was implemented with an epsilon value of 0.1 and 1000 trials.

The results show that Route D achieved the highest average reward of 2.492 and was selected 927 times. Therefore, Route D is the best-performing strategy in this simulated experiment.

The experiment demonstrates how Multi-Armed Bandit algorithms can balance exploration and exploitation and help an autonomous warehouse robot identify a more rewarding navigation strategy.
