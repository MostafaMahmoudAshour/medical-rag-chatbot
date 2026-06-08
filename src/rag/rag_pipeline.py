from src.retrieval.retriever import Retriever
from src.prompts.medical_prompts import MedicalPromptBuilder
from src.llm.llm_service import GeminiService

class MedicalRagPipeline:
    def __init__(self, retriever: Retriever):
        self.retriever = retriever
        self.llm = GeminiService()

    def ask(self, question: str):
        results = self.retriever.retrieve(question)
        context = self.retriever.build_context(results)
        prompt = MedicalPromptBuilder.build(question, context)
        answer = self.llm.generate(prompt)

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