# 🧺 Advanced Household RL Agent (Hackathon Ready)

milk_days = 2
rice_days = 10
vegetable_days = 3
budget = 200

total_reward = 0

for day in range(1, 6):
    print("\n📅 Day", day)

    def show(v):
        return v if v >= 0 else "Consumed"

    print("Milk:", show(milk_days))
    print("Rice:", show(rice_days))
    print("Vegetables:", show(vegetable_days))
    print("Budget:", budget)

    # -------- PRIORITY CALCULATION --------
    items = {}

    if milk_days > 0:
        items["milk"] = 10 / milk_days   # higher urgency if less days

    if vegetable_days > 0:
        items["vegetables"] = 10 / vegetable_days

    if rice_days > 0:
        items["rice"] = 2 / rice_days    # lower priority item

    if not items:
        print("✅ All items consumed!")
        break

    # -------- AGENT DECISION --------
    action = max(items, key=items.get)

    # -------- REWARD & REASON --------
    if action == "milk":
        reward = 10
        reason = "High urgency: Milk expires soon"

        milk_days = -1

    elif action == "vegetables":
        reward = 10
        reason = "Vegetables have high spoilage risk"

        vegetable_days = -1

    else:
        reward = -2
        reason = "Rice is low priority (long shelf life)"

        rice_days = -1

    # -------- BUDGET LOGIC --------
    if budget < 100:
        reward -= 2
        reason += " | Budget is low, conserve resources"

    # -------- DAILY DECAY --------
    if milk_days > 0:
        milk_days -= 1

    if rice_days > 0:
        rice_days -= 1

    if vegetable_days > 0:
        vegetable_days -= 1

    # -------- WASTE PENALTY --------
    if milk_days == 0:
        reward -= 15
        print("❌ Milk wasted!")

    if vegetable_days == 0:
        reward -= 15
        print("❌ Vegetables wasted!")

    # -------- UPDATE --------
    total_reward += reward

    print("🤖 Action:", action)
    print("Priority Score:", round(items[action], 2))
    print("Reward today:", reward)
    print("Reason:", reason)

# -------- FINAL RESULT --------
print("\n📊 Final Score:", total_reward)