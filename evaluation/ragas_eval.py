from ragas import evaluate
from datasets import Dataset
from ragas.metrics import faithfulness, answer_relevancy


def run_ragas_evaluation(questions, answers, contexts):
    data = Dataset.from_dict(
        {"question": questions, "answer": answers, "contexts": contexts}
    )

    result = evaluate(data, metrics=[faithfulness, answer_relevancy])

    print(result)
    return result
