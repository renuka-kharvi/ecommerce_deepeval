
from src.dataset.rag_dataset import rag_dataset
from deepeval.test_case import LLMTestCase
from src.agent_client.chat_agent_api import ChatAgentAPI
from src.judge_model import judge_model
from deepeval import assert_test
from deepeval.metrics import (ContextualPrecisionMetric,
                            ContextualRecallMetric,
                            ContextualRelevancyMetric,
                            FaithfulnessMetric,
                            AnswerRelevancyMetric)
from deepeval import evaluate
import pytest


@pytest.mark.parametrize("golden",rag_dataset.goldens)
def test_rag_metrics(golden,request_context):
   chat= ChatAgentAPI(request_context)
   rag_resp=chat.chat_agent(golden.input)
   test_cases=LLMTestCase(input=golden.input,
                    expected_output=golden.expected_output,
                    context=golden.context,
                    retrieval_context=rag_resp.get("retrieved_context"),
                    actual_output=rag_resp.get("Message"))
   metrics=[
        ContextualRecallMetric(model=judge_model,threshold=0.8),
        ContextualPrecisionMetric(model=judge_model,threshold=0.8),
        ContextualRelevancyMetric(model=judge_model,threshold=0.8),
        FaithfulnessMetric(model=judge_model,threshold=0.7),
        AnswerRelevancyMetric(model=judge_model,threshold=0.8)

        ]

   assert_test(test_cases, metrics,run_async=False)
    # evaluate(test_cases=test_cases,metrics=metrics)
