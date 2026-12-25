
from langchain_openai import ChatOpenAI

from app.config import OPENAI_API_KEY, OPENAI_MODEL


class AIManager:

    def __init__(self):

        self.model = ChatOpenAI(
            model=OPENAI_MODEL,
            api_key=OPENAI_API_KEY,
            temperature=0.2
        )

    def ask_ai(self, prompt):

        try:
            response = self.model.invoke(prompt)

            return response.content

        except Exception as error:

            return f"AI Error: {error}"


# Test AI Manager
if __name__ == "__main__":

    manager = AIManager()

    result = manager.ask_ai(
        "Explain what a multi-agent AI coding assistant is."
    )

    print("\nAI RESPONSE:")
    print(result)
