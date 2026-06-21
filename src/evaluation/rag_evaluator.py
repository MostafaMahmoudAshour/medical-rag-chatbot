from ragas import evaluate
from datasets import Dataset

from ragas.metrics import _faithfulness, _answer_relevance, _context_precision, _context_recall
 

class RAGEvaluator:

    def __init__(self, rag_pipeline):

        self.rag = rag_pipeline

    def build_dataset(self, test_cases):

        data = {
            "question": [],
            "answer": [],
            "contexts": [],
            "ground_truth": []
        }

        for item in test_cases:

            response = self.rag.ask(
                item["question"]
            )

            data["question"].append(
                item["question"]
            )

            data["answer"].append(
                response["answer"]
            )

            data["contexts"].append(
                [
                    r["source"]
                    for r in response["sources"]
                ]
            )

            data["ground_truth"].append(
                item["ground_truth"]
            )

        return Dataset.from_dict(data)

    def evaluate(self, dataset):

        result = evaluate(
            dataset,
            metrics=[
                _faithfulness,
                _answer_relevance,
                _context_precision,
                _context_recall
            ]
        )

        return result