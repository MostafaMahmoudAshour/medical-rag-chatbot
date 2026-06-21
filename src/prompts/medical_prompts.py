class MedicalPromptBuilder:

    @staticmethod
    def build(question: str, context: str, history: str):

        return f"""
            You are a medical assistant.

            Use ONLY the provided medical context to answer the question.
            If the answer is not in the context, say "I don't know based on the provided documents."
            Do not invent or hallucinate information.
            Resolve pronouns using the conversation history when the question refers to an earlier topic.
            Provide a factual answer.

            Conversation History:
            {history}

            Context:
            {context}

            Question:
            {question}

            Answer:
            """