from agents.recruiter_agent import run_recruiter


def main():
    results = run_recruiter(limit=10)

    print("Recruiter Agent Report")
    print("----------------------")

    if not results:
        print("No jobs passed the Rule Engine or no unscored jobs are available.")
        return

    for item in results:
        job = item["job"]
        analysis = item["analysis"]

        print()
        print(job["company"])
        print(job["title"])
        print("Score:", analysis["overall_score"])
        print("Recommendation:", analysis["recommendation"])
        print("Summary:", analysis["summary"])


if __name__ == "__main__":
    main()
