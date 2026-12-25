from agents.manager import AIManager


def main():

    manager = AIManager()

    prompt = """
    You are CODEPILOT AI.

    Explain your role as an AI Manager
    in three simple bullet points.
    """

    response = manager.ask_ai(prompt)

    print("CODEPILOT AI TEST")
    print("-----------------")
    print(response)


if __name__ == "__main__":
    main()