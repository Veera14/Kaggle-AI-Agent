from project.core.main_agent import run_session


def interactive_loop() -> None:
    """
    Simple interactive loop for Colab or terminal runs.
    """
    print("HealthyLiving Advisor")
    print("Type 'quit' to exit.\n")
    user_id = "demo_user"

    while True:
        try:
            user_input = input("Describe your day: ")
        except EOFError:
            break

        if user_input.strip().lower() in {"quit", "exit"}:
            break

        response = run_session(user_input=user_input, user_id=user_id)
        print("\n--- Advisor Response ---")
        print(response)
        print("\n")


if __name__ == "__main__":
    interactive_loop()
