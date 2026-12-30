
import numpy as np
import matplotlib.pyplot as plt

# Task 12: Comparison of Navigation Strategies

np.random.seed(42)

# Assumed reward means for four navigation strategies
true_rewards = np.array([1.0, 1.5, 2.0, 2.5])

total_trials = 1000
epsilon = 0.1

def run_algorithm(method):
    counts = np.zeros(4, dtype=int)
    rewards_sum = np.zeros(4)
    total_reward = 0

    for t in range(total_trials):

        # Try every strategy once
        if t < 4:
            action = t

        elif method == "Rule-Like":
            # Fixed strategy
            action = 0

        elif method == "Greedy":
            # Always choose the current best estimate
            action = np.argmax(rewards_sum / counts)

        elif method == "Epsilon-Greedy":
            # Explore or exploit
            if np.random.random() < epsilon:
                action = np.random.randint(4)
            else:
                action = np.argmax(rewards_sum / counts)

        elif method == "UCB":
            # Upper Confidence Bound
            average = rewards_sum / counts
            bonus = np.sqrt(
                2 * np.log(t + 1) / counts
            )
            action = np.argmax(average + bonus)

        # Generate reward
        reward = np.random.normal(
            true_rewards[action], 1.0
        )

        counts[action] += 1
        rewards_sum[action] += reward
        total_reward += reward

    average_reward = total_reward / total_trials

    return average_reward, counts


# Compare algorithms
algorithms = [
    "Rule-Like",
    "Greedy",
    "Epsilon-Greedy",
    "UCB"
]

results = {}

print("NAVIGATION STRATEGY COMPARISON")
print("-----------------------------------")

for algorithm in algorithms:
    average, counts = run_algorithm(algorithm)
    results[algorithm] = average

    print(f"{algorithm:<18}: {average:.3f}")

print("-----------------------------------")

best_algorithm = max(results, key=results.get)

print("Best Average Reward:", best_algorithm)

# Generate performance graph
plt.figure(figsize=(9, 5))

plt.bar(
    results.keys(),
    results.values()
)

plt.title("Comparison of Navigation Algorithms")
plt.xlabel("Navigation Algorithm")
plt.ylabel("Average Reward")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("task-12-average-reward-comparison.png")
plt.show()

print("\nPerformance graph saved successfully.")
