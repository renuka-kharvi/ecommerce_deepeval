import os

os.environ.setdefault("DEEPEVAL_PER_ATTEMPT_TIMEOUT_SECONDS_OVERRIDE", "300")
os.environ.setdefault("DEEPEVAL_PER_TASK_TIMEOUT_SECONDS_OVERRIDE", "600")

from deepeval import evaluate
from deepeval.evaluate.configs import AsyncConfig, CacheConfig
from deepeval.metrics import (
    ConversationCompletenessMetric,
    ConversationToolCorrectnessMetric,
    GoalAccuracyMetric,
    KnowledgeRetentionMetric,
    RoleAdherenceMetric,
    ToolUseMetric,
    TopicAdherenceMetric,
    TurnContextualPrecisionMetric,
    TurnContextualRecallMetric,
    TurnContextualRelevancyMetric,
    TurnFaithfulnessMetric,
    TurnRelevancyMetric,
)
from deepeval.test_case import ConversationalTestCase, ToolCall, Turn

from src.agent_client.chat_agent_api import chat_agent
from src.dataset.multiturn_dataset import multi_turn_dataset
from src.judge_model import judge_model

# Define all tools your agent has access to so ToolUseMetric can judge tool selection
AVAILABLE_TOOLS: list[ToolCall] = [
    ToolCall(name="search_products", input_parameters={}),
    ToolCall(name="get_product_details", input_parameters={}),
    ToolCall(name="add_to_cart", input_parameters={}),
    ToolCall(name="checkout_order", input_parameters={}),
    ToolCall(name="list_orders", input_parameters={}),
    ToolCall(name="get_order_by_id", input_parameters={}),
    ToolCall(name="cancel_order", input_parameters={}),
]

# Define allowed domain topics for TopicAdherenceMetric
RELEVANT_TOPICS: list[str] = [
    "product search and catalog details",
    "shopping cart and order checkout",
    "order status, order history, and order cancellation",
    "refund and return policies",
    "account authorization and order access permissions",
]


def build_multiturn_test_cases() -> list[ConversationalTestCase]:
    test_cases: list[ConversationalTestCase] = []

    for golden in multi_turn_dataset.goldens:
        live_turns: list[Turn] = []
        user_prompts = [t.content for t in (golden.turns or []) if t.role == "user"]

        for prompt in user_prompts:
            live_turns.append(Turn(role="user", content=prompt))
            resp = chat_agent(prompt)

            raw_tools = resp.get("tools_called") or resp.get("tool_calls") or []
            tools_called = [
                ToolCall(
                    name=item.get("tool") or item.get("name") or "",
                    input_parameters=item.get("args") or item.get("input_parameters") or {},
                    output=item.get("output"),
                )
                for item in raw_tools
            ]

            retrieval_context = (
                resp.get("retrieved_context")
                or resp.get("retrieval_context")
                or None
            )

            live_turns.append(
                Turn(
                    role="assistant",
                    content=(
                        resp.get("Message")
                        or resp.get("message")
                        or resp.get("response")
                        or ""
                    ),
                    tools_called=tools_called or None,
                    retrieval_context=retrieval_context,
                )
            )

        meta = golden.additional_metadata or {}
        test_cases.append(
            ConversationalTestCase(
                turns=live_turns,
                scenario=golden.scenario,
                expected_outcome=golden.expected_outcome,
                chatbot_role=(
                    "An e-commerce customer support agent that searches products, "
                    "manages carts and orders, answers policy questions accurately, "
                    "and enforces user authorization."
                ),
                expected_tools=meta.get("expected_tools"),
            )
        )

    return test_cases


def test_all_multiturn_metrics(threshold: float = 0.7) -> None:
    test_cases = build_multiturn_test_cases()
    if not test_cases:
        return

    metrics = [
        TurnRelevancyMetric(model=judge_model, threshold=threshold),
        RoleAdherenceMetric(model=judge_model, threshold=threshold),
        KnowledgeRetentionMetric(model=judge_model, threshold=threshold),
        ConversationCompletenessMetric(model=judge_model, threshold=threshold),
        GoalAccuracyMetric(model=judge_model, threshold=threshold),
        ToolUseMetric(available_tools=AVAILABLE_TOOLS, model=judge_model, threshold=threshold),
        ConversationToolCorrectnessMetric(threshold=threshold),
        TurnFaithfulnessMetric(model=judge_model, threshold=threshold),
        TurnContextualPrecisionMetric(model=judge_model, threshold=threshold),
        TurnContextualRecallMetric(model=judge_model, threshold=threshold),
        TurnContextualRelevancyMetric(model=judge_model, threshold=threshold),
    ]

    evaluate(
        test_cases=test_cases,
        metrics=metrics,
        async_config=AsyncConfig(max_concurrent=2, throttle_value=1),
        cache_config=CacheConfig(write_cache=False, use_cache=False),
    )


if __name__ == "__main__":
    test_all_multiturn_metrics(threshold=0.7)