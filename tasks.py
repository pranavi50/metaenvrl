from env import HouseholdEnv


# ✅ EASY TASK
def easy_task():
    env = HouseholdEnv()
    state = env.reset()

    done = False
    total_reward = 0

    while not done:
        # Always pick most urgent item
        valid_items = {k: v for k, v in state["items"].items() if isinstance(v, int) and v > 0}
        if not valid_items:
            break

        action = min(valid_items, key=valid_items.get)

        state, reward, done, info = env.step(action)
        total_reward += reward

    # Normalize score (0 to 1)
    score = max(0, min(1, total_reward / 50))
    return score


# ✅ MEDIUM TASK
def medium_task():
    env = HouseholdEnv()
    state = env.reset()

    done = False
    total_reward = 0

    while not done:
        valid_items = {k: v for k, v in state["items"].items() if isinstance(v, int) and v > 0}
        if not valid_items:
            break

        # Sometimes make wrong decision
        if len(valid_items) > 1:
            action = list(valid_items.keys())[0]
        else:
            action = min(valid_items, key=valid_items.get)

        state, reward, done, info = env.step(action)
        total_reward += reward

    score = max(0, min(1, total_reward / 50))
    return score


# ✅ HARD TASK
def hard_task():
    env = HouseholdEnv()
    state = env.reset()

    done = False
    total_reward = 0

    step_count = 0

    while not done and step_count < 10:
        valid_items = {k: v for k, v in state["items"].items() if isinstance(v, int) and v > 0}
        if not valid_items:
            break

        # Random-like poor decisions (simulate weak agent)
        action = list(valid_items.keys())[-1]

        state, reward, done, info = env.step(action)
        total_reward += reward
        step_count += 1

    score = max(0, min(1, total_reward / 50))
    return score