# RL Household Agent

## About

This project is a simple implementation of a household resource management system using a Reinforcement Learning idea.

The agent decides which item to consume daily based on priority. The aim is to reduce waste and use items efficiently.

---

## Problem

In daily life, we often forget to use items before they expire (like milk or vegetables).
This project simulates a system that helps in choosing what to use first.

---

## Approach

* Each day the agent checks available items
* It selects one item to consume
* Rewards are given based on priority

Milk and vegetables have higher priority because they expire faster.
Rice has low priority because it lasts longer.

---

## Files

* env.py → environment logic
* tasks.py → different task levels
* grader.py → calculates score
* inference.py → runs the agent
* openenv.yaml → config file
* Dockerfile → for container setup

---

## Tasks

* Easy → clear priorities
* Medium → slightly mixed
* Hard → more random / tricky

---

## How to Run

Install dependencies:

```
pip install -r requirements.txt
```

Run tasks:

```
python tasks.py
```

Run grading:

```
python grader.py
```

Run inference:

```
python inference.py
```

---

## Output Example

```
[START] task=easy env=household_env model=baseline-agent
[STEP] step=1 action=milk reward=10.00 done=false
[STEP] step=2 action=vegetables reward=10.00 done=false
[STEP] step=3 action=rice reward=10.00 done=true
[END] success=true steps=3 score=0.60
```

---

## Notes

* Simple logic used (priority-based)
* Can be improved using actual RL algorithms
* Works for demonstration purpose

---


