
import random

# Multi-Armed Bandit: Warehouse Robot Navigation

random.seed(42)

# Four navigation strategies
routes = ["Route A", "Route B", "Route C", "Route D"]

# Normal distribution parameters: (mean, standard deviation)
means = [1.0, 1.5, 2.0, 2.5]
std_devs = [0.5, 1.0, 0.8, 1.2]

# Simulation settings
epsilon = 0.1
total_trials = 1000
number_of_arms = len(routes)

# Initialise counts and reward totals
counts = [0] * number_of_arms
total_rewards = [0.0] * number_of_arms

# Select every route once for initial exploration
for arm in range(number_of_arms):
    reward = random.gauss(means[arm], std_devs[arm])
    counts[arm] += 1
    total_rewards[arm] += reward

# Epsilon-greedy algorithm
for trial in range(number_of_arms, total_trials):

    # Exploration
    if random.random() < epsilon:
        selected_arm = random.randrange(number_of_arms)

    # Exploitation
    else:
        average_rewards = [
            total_rewards[i] / counts[i]
            for i in range(number_of_arms)
        ]

        best_reward = max(average_rewards)

        best_arms = [
            i for i in range(number_of_arms)
            if average_rewards[i] == best_reward
        ]

        selected_arm = random.choice(best_arms)

    # Generate reward from selected route
    reward = random.gauss(
        means[selected_arm],
        std_devs[selected_arm]
    )

    # Update selection count and reward
    counts[selected_arm] += 1
    total_rewards[selected_arm] += reward

# Calculate average rewards
average_rewards = [
    total_rewards[i] / counts[i]
    for i in range(number_of_arms)
]

overall_average = sum(total_rewards) / total_trials

# Display results
print("MULTI-ARMED BANDIT SIMULATION")
print("---------------------------------------------")
print("Total Trials:", total_trials)
print("Epsilon:", epsilon)
print()

print("{:<12} {:<15} {:<15}".format(
    "Route", "Selections", "Average Reward"
))

print("---------------------------------------------")

for i in range(number_of_arms):
    print("{:<12} {:<15} {:.3f}".format(
        routes[i],
        counts[i],
        average_rewards[i]
    ))

print("---------------------------------------------")
print("Overall Average Reward:", round(overall_average, 3))

best_arm = average_rewards.index(max(average_rewards))

print("Best Navigation Strategy:", routes[best_arm])
