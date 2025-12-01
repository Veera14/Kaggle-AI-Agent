from project.core.main_agent import run_session


def main() -> None:
    """
    Run a short scripted demo of the multi-agent system.
    """
    user_id = "demo_user"
    sample_inputs = [
        "I slept 5 hours, skipped breakfast, had fast food for dinner and felt very stressed.",
        "Last night I managed 7 hours of sleep and had some vegetables at lunch, stress was low.",
    ]

    for text in sample_inputs:
        print(f"\nUser: {text}")
        response = run_session(user_input=text, user_id=user_id)
        print("\nAdvisor:")
        print(response)
        print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
