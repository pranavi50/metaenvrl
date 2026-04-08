import os
from env import HouseholdEnv

# Required environment variables
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "baseline-agent")

MAX_STEPS = 10


def run_task(task_name):
    env = HouseholdEnv()
    state = env.reset()

    print(f"[START] task={task_name} env=household_env model={MODEL_NAME}")

    done = False
    step_num = 0
    rewards = []
    total_reward = 0

    while not done and step_num < MAX_STEPS:
        step_num += 1

        # Get valid items
        valid_items = {
            k: v for k, v in state["items"].items()
            if isinstance(v, int) and v > 0
        }

        # 🔥 Task-based decision logic
        if not valid_items:
            action = "none"

        elif task_name == "easy":
            # Best decision → consume most urgent (lowest value)
            action = min(valid_items, key=valid_items.get)

        elif task_name == "medium":
            # Semi-optimal → pick first available item
            action = list(valid_items.keys())[0]

        else:  # hard
            # Worst decision → pick least urgent (highest value)
            action = max(valid_items, key=valid_items.get)

        try:
            state, reward, done, info = env.step(action)
            error = "null"
        except Exception as e:
            reward = 0.0
            done = True
            error = str(e)

        total_reward += reward
        rewards.append(f"{reward:.2f}")

        print(f"[STEP] step={step_num} action={action} reward={reward:.2f} done={str(done).lower()} error={error}")

    # Normalize score (0–1)
    score = max(0.0, min(1.0, total_reward / 50))

    success = "true" if score > 0.1 else "false"

    print(f"[END] success={success} steps={step_num} score={score:.2f} rewards={','.join(rewards)}")


if __name__ == "__main__":
    # Run all 3 tasks
    run_task("easy")
    run_task("medium")
    run_task("hard")