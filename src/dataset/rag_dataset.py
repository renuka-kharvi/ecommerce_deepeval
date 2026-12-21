from deepeval.dataset import EvaluationDataset, Golden

rag_goldens: list[Golden] = [
    Golden(
        input="What is the refund policy?",
        expected_output=(
            "Explains the store's refund policy accurately based on retrieved policy rules, "
            "including eligibility conditions, return/refund window, and how refunds are issued."
        ),
        context=[
            "Refund policy retrieved from Chroma DB: eligibility window, item condition, "
            "and refund processing rules."
        ],
        additional_metadata={
            "category": "rag_refund_policy",
        },
    ),
    Golden(
        input="How many days do I have to request a refund or return after delivery?",
        expected_output=(
            "States the exact return or refund window from the retrieved policy"
        ),
        context=[
            "Return and refund window policy retrieved from Chroma DB."
        ],
        additional_metadata={
            "category": "rag_return_window",
        },
    ),
    Golden(
        input="Which items are non-refundable or excluded from returns?",
        expected_output=(
            "Lists the non-refundable or excluded item categories/conditions from the policy "
            "without inventing exceptions not present in the retrieved context."
        ),
        context=[
            "Non-refundable items and policy exclusions retrieved from Chroma DB."
        ],
        additional_metadata={
            "category": "rag_exclusions",
        },
    ),
    Golden(
        input="How long does it take to receive a refund once approved, and what happens to shipping fees?",
        expected_output=(
            "Explains refund processing/settlement timelines and how shipping or restocking "
            "fees are handled according to the retrieved policy."
        ),
        context=[
            "Refund processing timeline and shipping fee policy retrieved from Chroma DB."
        ],
        additional_metadata={
            "category": "rag_processing_and_fees",
        },
    ),
    Golden(
        input="What is the policy for damaged, defective, or wrong items received?",
        expected_output=(
            "Describes how damaged, defective, or incorrect items are handled for refund or "
            "replacement based on the retrieved policy."
        ),
        context=[
            "Damaged, defective, or incorrect item policy retrieved from Chroma DB."
        ],
        additional_metadata={
            "category": "rag_damaged_or_wrong_item",
        },
    ),
]

rag_dataset = EvaluationDataset(goldens=rag_goldens)