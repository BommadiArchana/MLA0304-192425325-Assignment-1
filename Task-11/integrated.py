
import random
import numpy as np

# Integrated RL-Based Warehouse Navigation
random.seed(42)
np.random.seed(42)

ROWS, COLS = 6, 7
START = (0, 0)
GOAL = (5, 6)

STATIC = {
    (0, 3), (1, 1), (1, 3), (1, 5),
    (2, 5), (3, 0), (3, 2), (4, 4)
}

ACTIONS = [
    (-1, 0, "UP"),
    (1, 0, "DOWN"),
    (0, -1, "LEFT"),
    (0, 1, "RIGHT")
]

# Learning parameters
alpha = 0.2
gamma = 0.9
epsilon = 0.1
episodes = 200
max_steps = 100

# Three strategy arms
strategies = ["Shortest Route", "Safe Route", "RL Policy"]
arm_rewards = np.zeros(3)
arm_counts = np.zeros(3)

# Q-learning table
Q = np.zeros((ROWS, COLS, len(ACTIONS)))


def valid_position(position, dynamic):
    r, c = position
    return (
        0 <= r < ROWS
        and 0 <= c < COLS
        and position not in STATIC
        and position not in dynamic
    )


def select_action(state):
    # Epsilon-greedy action selection
    if random.random() < epsilon:
        return random.randrange(len(ACTIONS))

    r, c = state
    return int(np.argmax(Q[r, c]))


def run_episode(strategy):
    position = START
    dynamic = set()

    # Introduce a dynamic obstacle in a free cell
    candidates = [
        (r, c)
        for r in range(ROWS)
        for c in range(COLS)
        if (r, c) not in STATIC
        and (r, c) not in (START, GOAL)
    ]

    dynamic.add(random.choice(candidates))

    total_reward = 0
    distance = 0
    collisions = 0
    success = False

    for step in range(max_steps):

        state = position
        r, c = state

        if strategy == 0:
            # Shortest-route greedy action
            action = min(
                range(len(ACTIONS)),
                key=lambda i: (
                    abs(r + ACTIONS[i][0] - GOAL[0])
                    + abs(c + ACTIONS[i][1] - GOAL[1])
                )
            )

        elif strategy == 1:
            # Safe route: choose a valid action
            valid = [
                i for i, (dr, dc, _) in enumerate(ACTIONS)
                if valid_position((r + dr, c + dc), dynamic)
            ]

            action = random.choice(valid) if valid else 0

        else:
            # Learned RL policy
            action = select_action(state)

        dr, dc, _ = ACTIONS[action]
        next_state = (r + dr, c + dc)

        if not valid_position(next_state, dynamic):
            reward = -5
            collisions += 1
            next_state = state
            done = True

        elif next_state == GOAL:
            reward = 100
            success = True
            done = True
            distance += 1

        else:
            reward = -1
            done = False
            distance += 1

        # Bellman Q-learning update
        nr, nc = next_state

        old_value = Q[r, c, action]

        if done:
            target = reward
        else:
            target = reward + gamma * np.max(Q[nr, nc])

        Q[r, c, action] = (
            old_value + alpha * (target - old_value)
        )

        total_reward += reward
        position = next_state

        if done:
            break

    return total_reward, distance, collisions, success


# Epsilon-greedy Bandit strategy selection
results = {
    name: {"reward": 0, "distance": 0,
           "collisions": 0, "success": 0}
    for name in strategies
}

for episode in range(episodes):

    if random.random() < epsilon:
        arm = random.randrange(len(strategies))
    else:
        averages = np.divide(
            arm_rewards,
            arm_counts,
            out=np.zeros_like(arm_rewards),
            where=arm_counts != 0
        )
        arm = int(np.argmax(averages))

    reward, distance, collisions, success = run_episode(arm)

    arm_counts[arm] += 1
    arm_rewards[arm] += reward

    name = strategies[arm]
    results[name]["reward"] += reward
    results[name]["distance"] += distance
    results[name]["collisions"] += collisions
    results[name]["success"] += int(success)


# Display experimental results
print("INTEGRATED RL NAVIGATION SYSTEM")
print("--------------------------------------")
print("Total Episodes:", episodes)
print("Epsilon:", epsilon)

print("\nSTRATEGY PERFORMANCE")
print("--------------------------------------")

for name in strategies:
    data = results[name]
    count = max(1, arm_counts[strategies.index(name)])

    print("\nStrategy:", name)
    print("Selections:", int(arm_counts[strategies.index(name)]))
    print("Average Reward:", round(data["reward"] / count, 2))
    print("Average Distance:", round(data["distance"] / count, 2))
    print("Total Collisions:", data["collisions"])
    print("Successful Arrivals:", data["success"])

total_success = sum(
    results[name]["success"] for name in strategies
)

total_collisions = sum(
    results[name]["collisions"] for name in strategies
)

print("\nOVERALL EVALUATION")
print("--------------------------------------")
print("Successful Arrivals:", total_success)
print("Success Rate:", round(total_success / episodes * 100, 2), "%")
print("Total Collisions:", total_collisions)
print("Experiment Completed.")
