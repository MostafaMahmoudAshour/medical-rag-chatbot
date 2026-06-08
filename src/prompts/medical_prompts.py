class MedicalPromptBuilder:

    @staticmethod
    def build( question: str, context: str, history: str):

        return f"""
            You are a medical assistant.

            Use ONLY the provided medical context.

            Conversation History:
            {history}

            Context:
            {context}

            Question:
            {question}

            Answer:
            """