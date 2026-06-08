class MedicalPromptBuilder:

    @staticmethod
    def build( question: str, context: str):

        return f"""
            You are a medical assistant.

            Answer ONLY using the provided context.

            If the answer is not found in the context, say:

            "I could not find the answer in the provided medical documents."

            Context:
            {context}

            Question:
            {question}

            Answer:
            """