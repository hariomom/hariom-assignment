"""Problem Statement 1, Q2: Data Processing and Visualization.

Fetches students' test scores from an API, calculates the average score,
and creates a bar chart (saved as scores_chart.png). If the API is
unreachable, built-in sample data is used so the script still runs.
"""
import requests
import matplotlib
matplotlib.use("Agg")  # save to file without needing a display
import matplotlib.pyplot as plt

API_URL = "https://jsonplaceholder.typicode.com/users"

SAMPLE_SCORES = [
    {"name": "Aarav", "score": 85},
    {"name": "Diya", "score": 92},
    {"name": "Kabir", "score": 78},
    {"name": "Meera", "score": 88},
    {"name": "Rohan", "score": 67},
    {"name": "Sana", "score": 95},
    {"name": "Vikram", "score": 73},
    {"name": "Isha", "score": 81},
]


def fetch_scores():
    """Fetch student records from the API and map them to test scores.

    jsonplaceholder is a free fake REST API. It returns user records, so
    each user's id is mapped to a deterministic score for demonstration.
    In a real system this endpoint would return actual test scores.
    """
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        students = []
        for user in response.json()[:8]:
            score = 55 + (user["id"] * 7) % 45  # demo score, 55-99
            parts = [p for p in user["name"].split()
                     if p not in ("Mr.", "Mrs.", "Ms.", "Dr.")]
            students.append({"name": parts[0], "score": score})
        if students:
            print(f"Fetched {len(students)} student records from the API.")
            return students
    except requests.RequestException as exc:
        print(f"API not reachable ({exc}); using sample data.")
    return SAMPLE_SCORES


def main():
    students = fetch_scores()
    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    average = sum(scores) / len(scores)
    print("\nStudent scores:")
    for student in students:
        print(f"  {student['name']:<10} {student['score']}")
    print(f"\nAverage score: {average:.2f}")
    print(f"Highest score: {max(scores)}  |  Lowest score: {min(scores)}")

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, scores, color="#4C72B0", edgecolor="white")
    plt.axhline(average, color="#C44E52", linestyle="--",
                label=f"Average = {average:.1f}")
    for bar, score in zip(bars, scores):
        plt.text(bar.get_x() + bar.get_width() / 2, score + 1,
                 str(score), ha="center", fontsize=9)
    plt.title("Students' Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score (out of 100)")
    plt.ylim(0, 110)
    plt.legend()
    plt.tight_layout()
    plt.savefig("scores_chart.png", dpi=150)
    print("\nBar chart saved as scores_chart.png")


if __name__ == "__main__":
    main()
