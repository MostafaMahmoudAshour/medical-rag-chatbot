from src.evaluation.dataset import get_test_dataset
from src.evaluation.rag_evaluator import RAGEvaluator

from src.retrieval.retriever import Retriever
from src.rag.rag_pipeline import MedicalRagPipeline


def main():

    rag_pipeline = MedicalRagPipeline()

    evaluator = RAGEvaluator(rag_pipeline)

    test_data = get_test_dataset()

    dataset = evaluator.build_dataset(
        test_data
    )

    results = evaluator.evaluate(dataset)

    print(results)


if __name__ == "__main__":

    main()