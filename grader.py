from tasks import easy_task, medium_task, hard_task


def grade_all_tasks():
    results = {}

    # Run all tasks
    easy_score = easy_task()
    medium_score = medium_task()
    hard_score = hard_task()

    # Ensure scores are between 0 and 1
    easy_score = max(0.0, min(1.0, easy_score))
    medium_score = max(0.0, min(1.0, medium_score))
    hard_score = max(0.0, min(1.0, hard_score))

    results["easy"] = easy_score
    results["medium"] = medium_score
    results["hard"] = hard_score

    # Final average score
    final_score = (easy_score + medium_score + hard_score) / 3
    results["final_score"] = final_score

    return results


# For testing
if __name__ == "__main__":
    scores = grade_all_tasks()

    print("📊 Task Scores:")
    print(f"Easy: {scores['easy']:.2f}")
    print(f"Medium: {scores['medium']:.2f}")
    print(f"Hard: {scores['hard']:.2f}")
    print(f"Final Score: {scores['final_score']:.2f}")