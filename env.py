class HouseholdEnv:

    def __init__(self):
        self.reset()

    def reset(self):
        # Initial state
        self.items = {
            "milk": 2,
            "rice": 10,
            "vegetables": 3
        }
        self.budget = 200
        self.day = 1
        self.done = False
        self.total_reward = 0

        return self.state()

    def state(self):
        return {
            "day": self.day,
            "items": self.items,
            "budget": self.budget
        }

    def step(self, action):
        reward = 0
        reason = ""

        # VALID ITEMS ONLY
        valid_items = {k: v for k, v in self.items.items() if isinstance(v, int) and v > 0}

        if not valid_items:
            self.done = True
            return self.state(), 0, True, {"reason": "All items consumed"}

        # Choose most urgent item
        urgent_item = min(valid_items, key=valid_items.get)

        # Reward logic
        if action == urgent_item:
            reward += 10
            reason = f"{action} expires soon → good choice"
        else:
            reward -= 2
            reason = f"{action} not urgent"

        # Consume item
        if action in self.items and isinstance(self.items[action], int):
            self.items[action] = "Consumed"

        # Decrease expiry for remaining items
        for item in self.items:
            if isinstance(self.items[item], int):
                self.items[item] -= 1
                if self.items[item] <= 0:
                    reward -= 20
                    self.items[item] = "Expired"

        self.day += 1
        self.total_reward += reward

        # Check done
        if all(v in ["Consumed", "Expired"] for v in self.items.values()):
            self.done = True

        return self.state(), reward, self.done, {"reason": reason}