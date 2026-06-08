from src.retrieval.retriever import Retriever
from src.prompts.medical_prompts import MedicalPromptBuilder
from src.memory.conversation_memory import ConversationMemory
from src.llm.llm_service import GeminiService

class MedicalRagPipeline:
    def __init__(self, retriever: Retriever):
        self.retriever = retriever
        self.memory = ConversationMemory()
        self.llm = GeminiService()

    def ask(self, question: str):
        history_text = self.memory.format_history()
        retrieval_query = (history_text + "\nCurrent Question: " + question)
        results = self.retriever.retrieve(retrieval_query)
        context = self.retriever.build_context(results)
        prompt = MedicalPromptBuilder.build(question=question, context=context, history=history_text)
        
        self.memory.add_user_message(question)

        try:
            answer = self.llm.generate(prompt)

        except Exception as e:
            answer = f"Error generating response: {str(e)}"

        self.memory.add_assistant_message(answer)

        return {
            "answer": answer,
            "sources": [
                {
                    "source": r.payload["source"],
                    "page": r.payload["page"]
                }
                
                for r in results
            ]
        }