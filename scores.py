import matplotlib.pyplot as plt
import requests

URL = "http://localhost:8000/scores.json"


def main():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        students = response.json()
    except requests.RequestException as error:
        print(f"Could not fetch scores: {error}")
        return

    if not students:
        print("No scores found.")
        return

    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]
    average = sum(scores) / len(scores)
    print(f"Average score: {average:.2f}")

    plt.bar(names, scores)
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.2f}")
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.legend()
    plt.savefig("scores.png")
    plt.show()


main()