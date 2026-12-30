
import numpy as np

# Four warehouse navigation strategies
routes = ["Route A", "Route B", "Route C", "Route D"]

# Assumed mean rewards
true_means = np.array([1.0, 1.5, 2.0, 2.5])

# UCB algorithm
def ucb_bandit(means, steps=1000, seed=42):
    rng = np.random.default_rng(seed)

    k = len(means)
    count = np.zeros(k, dtype=int)
    total = np.zeros(k)
    rewards = []

    for t in range(steps):

        # Select every route once
        if t < k:
            action = t

        else:
            average = total / count
            bonus = np.sqrt(
                2 * np.log(t + 1) / count
            )

            ucb = average + bonus
            action = np.argmax(ucb)

        # Generate reward
        reward = rng.normal(means[action], 1.0)

        count[action] += 1
        total[action] += reward
        rewards.append(reward)

    estimated = total / count

    return count, estimated, np.sum(rewards)


# Epsilon-greedy algorithm
def epsilon_greedy(means, steps=1000, epsilon=0.1, seed=42):
    rng = np.random.default_rng(seed)

    k = len(means)
    count = np.zeros(k, dtype=int)
    total = np.zeros(k)
    rewards = []

    for t in range(steps):

        # Select every route once
        if t < k:
            action = t

        elif rng.random() < epsilon:
            # Exploration
            action = rng.integers(k)

        else:
            # Exploitation
            average = total / count
            action = np.argmax(average)

        reward = rng.normal(means[action], 1.0)

        count[action] += 1
        total[action] += reward
        rewards.append(reward)

    estimated = total / count

    return count, estimated, np.sum(rewards)


# Run both algorithms
ucb_counts, ucb_estimates, ucb_total = ucb_bandit(
    true_means
)

eg_counts, eg_estimates, eg_total = epsilon_greedy(
    true_means
)

# Display UCB results
print("UPPER CONFIDENCE BOUND RESULTS")
print("-----------------------------------------------")
print("Route\tSelections\tFrequency\tEstimated Reward")

for i in range(len(routes)):
    frequency = ucb_counts[i] / 1000 * 100

    print(
        f"{routes[i]}\t{ucb_counts[i]}\t\t"
        f"{frequency:.1f}%\t\t{ucb_estimates[i]:.3f}"
    )

print("Cumulative Reward:", round(ucb_total, 3))

# Display epsilon-greedy results
print("\nEPSILON-GREEDY RESULTS")
print("-----------------------------------------------")
print("Route\tSelections\tEstimated Reward")

for i in range(len(routes)):
    print(
        f"{routes[i]}\t{eg_counts[i]}\t\t"
        f"{eg_estimates[i]:.3f}"
    )

print("Cumulative Reward:", round(eg_total, 3))

# Compare algorithms
print("\nALGORITHM COMPARISON")
print("-----------------------------------------------")

if ucb_total > eg_total:
    print("UCB achieved the higher cumulative reward.")
else:
    print("Epsilon-Greedy achieved the higher cumulative reward.")
