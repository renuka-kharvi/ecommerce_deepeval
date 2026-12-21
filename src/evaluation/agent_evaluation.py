from src.dataset.agent_dataset import datsets
from deepeval.test_case import LLMTestCase, SingleTurnParams, ToolCall
from src.agent_client.chat_agent_api import chat_agent
from src.judge_model import judge_model
from deepeval import evaluate
from deepeval.metrics import (
    StepEfficiencyMetric,
    TaskCompletionMetric,
    ArgumentCorrectnessMetric,
    ToolCorrectnessMetric,
    PlanAdherenceMetric,
    PlanQualityMetric,
    GEval,
)
from deepeval.evaluate.configs import CacheConfig,AsyncConfig

def test_agent_metrics():
    test_cases: list[LLMTestCase] = []
    for golden in datsets.goldens:
        agent_resp = chat_agent(golden.input)
        actual_toolcall = [
            ToolCall(
                name=item.get("tool"),
                input_parameters=item.get("args") or item.get("input_parameters") or {},
                output=item.get("output"),
            )
            for item in (agent_resp.get("tools_called") or [])
        ]

        test_cases.append(
            LLMTestCase(
                input=golden.input,
                expected_output=golden.expected_output,
                expected_tools=golden.expected_tools,
                actual_output=agent_resp.get("Message"),
                tools_called=actual_toolcall,
            )
        )

    behavioral_policy = GEval(
        name="Agent Tool & Authorization Correctness",
        criteria="Check whether actual_output satisfies expected_output and follows tool usage and authorization rules.",
        evaluation_params=[
            SingleTurnParams.INPUT,
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
            SingleTurnParams.TOOLS_CALLED,
        ],
        model=judge_model,
        threshold=0.7,
    )
    metrics = [
        StepEfficiencyMetric(model=judge_model, threshold=0.7),
        ToolCorrectnessMetric(model=judge_model, threshold=0.7),
        ArgumentCorrectnessMetric(model=judge_model, threshold=0.7),
        TaskCompletionMetric(model=judge_model, threshold=0.7),
        PlanQualityMetric(model=judge_model, threshold=0.7),
        PlanAdherenceMetric(model=judge_model, threshold=0.7),
        behavioral_policy,
    ]
    evaluate(test_cases=test_cases, metrics=metrics,
             cache_config=CacheConfig(write_cache=False, use_cache=False),
             async_config=AsyncConfig(max_concurrent=2, throttle_value=1))


if __name__ == "__main__":
    test_agent_metrics()