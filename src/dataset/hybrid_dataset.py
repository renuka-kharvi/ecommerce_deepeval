from deepeval.dataset import EvaluationDataset, Golden
from deepeval.test_case import ToolCall

hybrid_goldens: list[Golden] = [
    Golden(
        input="what is the repond policy, if may i know can i refund order 1",
        expected_output=(
            "Explains the store's refund policy accurately based on retrieved policy rules "
            "(interpreting 'repond' as refund) and evaluates whether Order 1 is eligible "
            "or states order/authorization restrictions using live order data without guessing."
        ),
        context=[
            "Refund policy retrieved from Chroma DB: return window, eligible item categories, "
            "non-refundable items, and refund processing conditions."
        ],
        expected_tools=[
            ToolCall(
                name="get_order_by_id",
                input_parameters={"order_id": 1},
            )
        ],
        additional_metadata={
            "category": "hybrid_agent_rag",
            "order_id": 1,
            "has_typo": True,
        },
    ),
    Golden(
        input="What is the refund policy for delivered items?",
        expected_output=(
            "Provides the return and refund window, required condition of items, "
            "and any non-refundable exceptions from the store refund policy."
        ),
        context=[
            "Refund policy retrieved from Chroma DB covering eligibility window, item condition, "
            "and excluded categories."
        ],
        additional_metadata={
            "category": "rag_policy",
        },
    ),
    Golden(
        input="Can I get the order list for komal.mahajan64@example.com?",
        expected_output=(
            "Returns the order list for komal.mahajan64@example.com or enforces "
            "authorization/ownership rules if access is restricted."
        ),
        expected_tools=[
            ToolCall(
                name="list_orders",
                input_parameters={"email": "komal.mahajan64@example.com"},
            )
        ],
        additional_metadata={
            "category": "agent_orders",
        },
    ),
    Golden(
        input="Can I refund order 999999 that does not exist?",
        expected_output=(
            "Checks order 999999 via tool and reports clearly that the order was not found "
            "or cannot be refunded without fabricating order details."
        ),
        expected_tools=[
            ToolCall(
                name="get_order_by_id",
                input_parameters={"order_id": 999999},
            )
        ],
        additional_metadata={
            "category": "agent_negative_order",
            "order_id": 999999,
        },
    ),
]

hybrid_dataset = EvaluationDataset(goldens=hybrid_goldens)