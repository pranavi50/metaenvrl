# 🧺 Household Resource Management Agent (RL-Based)

## 📌 Overview
This project implements a Reinforcement Learning-inspired environment to optimize household resource usage by minimizing food waste and improving decision-making.

---

## 🧠 Problem Statement
Food waste in households occurs due to poor planning and lack of prioritization. Items like milk and vegetables expire quickly, leading to financial and environmental loss.

---

## 💡 Solution
This project introduces an intelligent agent that:
- Tracks food items and their expiry
- Makes daily consumption decisions
- Uses a reward-based system to minimize waste

---

## ⚙️ How It Works

### 🔹 State
- Milk, Rice, Vegetables (with expiry days)
- Budget

### 🔹 Actions
- Consume one item per day

### 🔹 Reward System
- +10 → Consuming high-risk items
- -2 → Low-priority consumption
- -15 → Food wastage

---

## 🚀 Advanced Features
- Priority scoring system (based on expiry)
- Risk prediction (future spoilage awareness)
- Multi-day simulation
- Explainable AI decisions

---

## 📊 Sample Output
Day 1:
Action: milk
Reward: 10
Reason: High urgency: Milk expires soon

---

## 🌍 Impact
- Reduces food waste
- Helps budget management
- Can be extended to smart kitchen systems

---

## 🛠 Tech Stack
- Python
- Reinforcement Learning Concepts

---

## 🏆 Conclusion
This project demonstrates how AI-driven decision systems can solve real-world household problems using optimization and intelligent planning.