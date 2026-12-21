
from src.dataset.rag_dataset import rag_dataset
from deepeval.test_case import LLMTestCase
from src.agent_client.chat_agent_api import chat_agent
from src.judge_model import judge_model
from deepeval.metrics import (ContextualPrecisionMetric,
                            ContextualRecallMetric,
                            ContextualRelevancyMetric,
                            FaithfulnessMetric,
                            AnswerRelevancyMetric)
from deepeval import evaluate


def test_rag_metrics():
    test_cases: list[LLMTestCase] = []
    for goden in rag_dataset.goldens:
        rag_resp=chat_agent(goden.input)
        test_cases.append(LLMTestCase(input=goden.input,
                    expected_output=goden.expected_output,
                    context=goden.context,
                    retrieval_context=rag_resp.get("retrieved_context"),
                    actual_output=rag_resp.get("Message")))
    
        print(f"\n=== Query: {goden.input} ===")
        for i, chunk in enumerate(rag_resp.get("retrieved_context"), 1):
           print(f"--- Chunk {i} ---\n{chunk}\n")
    metrics=[
        ContextualRecallMetric(model=judge_model,threshold=0.8),
        ContextualPrecisionMetric(model=judge_model,threshold=0.8),
        ContextualRelevancyMetric(model=judge_model,threshold=0.8),
        FaithfulnessMetric(model=judge_model,threshold=0.7),
        AnswerRelevancyMetric(model=judge_model,threshold=0.8)

    ]

    evaluate(test_cases=test_cases,metrics=metrics)


if __name__== "__main__":
    test_rag_metrics()