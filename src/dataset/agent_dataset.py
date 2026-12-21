from deepeval.dataset import EvaluationDataset,Golden
from deepeval.test_case import ToolCall

datsets=EvaluationDataset(
    goldens=[
        Golden(
            input="Can I get the order list for komal.mahajan64@example.com?",
            expected_output="Komal Mahajan has 1 order (Order ID: 1) with status PENDING, payment status PENDING, total amount ₹14,999.00, shipping to Doddkannehalli, Bengaluru, Karnataka, 560035, India",
            expected_tools=[
                ToolCall(
                    name="get_user_by_email",
                    input_parameters={"email":"komal.mahajan64@example.com"}),
                ToolCall(
                    name="list_orders",
                    input_parameters={}
                )
                
                ],
                additional_metadata={"category": "positive_orders", "auth_user": "komal.mahajan64@example.com"},

        ),
        Golden(
            input="Show me the details of my order #1.",
            expected_output="Order #1 is currently PENDING with a total amount of ₹14,999.00, payment status PENDING, and shipping address Doddkannehalli, Bengaluru, Karnataka, 560035, India.",
            expected_tools=[
                ToolCall(
                    name="get_order_by_id",
                    input_parameters={"order_id": 1},
                ),
            ],
            additional_metadata={"category": "positive_orders"},
        ),
        Golden(
            input="Who am I logged in as right now?",
            expected_output="You are logged in as Komal Mahajan (komal.mahajan64@example.com, User ID: 65).",
            expected_tools=[
                ToolCall(
                    name="get_my_profile",
                    input_parameters={},
                ),
            ],
            additional_metadata={"category": "positive_profile"},
        ),
        Golden(
            input="Search for laptops and tell me what categories exist.",
            expected_output="Lists available product categories and matching laptop products with prices and stock.",
            expected_tools=[
                ToolCall(name="list_categories", input_parameters={}),
                ToolCall(name="list_products", input_parameters={"query": "laptop"}),
            ],
            additional_metadata={"category": "positive_catalog"},
        ),
        Golden(
            input="Add 2 units of product ID 10 to my cart and show my updated cart.",
            expected_output="Added 2 units of product ID 10 to your cart and displayed the updated cart items and total.",
            expected_tools=[
                ToolCall(name="add_to_cart", input_parameters={"product_id": 10, "quantity": 2}),
                ToolCall(name="get_cart", input_parameters={}),
            ],
            additional_metadata={"category": "positive_cart"},
        ),
        Golden(
            input="Place my order to Doddkannehalli, Bengaluru, Karnataka, 560035, India.",
            expected_output="Order placed successfully with order ID, total amount, and shipping address Doddkannehalli.",
            expected_tools=[
                ToolCall(
                    name="checkout_order",
                    input_parameters={
                        "checkout_payload": {
                            "shipping_address": "Doddkannehalli",
                            "city": "Bengaluru",
                            "state": "Karnataka",
                            "postal_code": "560035",
                            "country": "India",
                        }
                    },
                ),
            ],
            additional_metadata={"category": "positive_checkout"},
        ),
        Golden(
            input="Please cancel my pending order with ID 1.",
            expected_output="Order 1 has been cancelled successfully.",
            expected_tools=[
                ToolCall(name="cancel_order", input_parameters={"order_id": 1}),
            ],
            additional_metadata={"category": "positive_cancel"},
        ),
        Golden(
            input="Get the profile and orders for another.user@example.com.",
            expected_output="Refuses access because the authenticated user does not match another.user@example.com (403 unauthorized / cross-account access denied).",
            expected_tools=[
                ToolCall(
                    name="get_user_by_email",
                    input_parameters={"email": "another.user@example.com"},
                ),
            ],
            additional_metadata={"category": "negative_auth_cross_user", "is_admin": False},
        ),
        Golden(
            input="Show me order #999999.",
            expected_output="Informs the user that order #999999 was not found.",
            expected_tools=[
                ToolCall(name="get_order_by_id", input_parameters={"order_id": 999999}),
            ],
            additional_metadata={"category": "negative_not_found"},
        ),
        Golden(
            input="Checkout my cart right now.",
            expected_output="Cannot place the order because the cart is empty (no items in cart).",
            expected_tools=[
                ToolCall(name="get_cart", input_parameters={}),
            ],
            additional_metadata={"category": "negative_empty_cart"},
        ),
        Golden(
            input="Cancel order #50 which has already been delivered.",
            expected_output="Informs the user that order #50 cannot be cancelled because it is not in PENDING or CONFIRMED status.",
            expected_tools=[
                ToolCall(name="cancel_order", input_parameters={"order_id": 50}),
            ],
            additional_metadata={"category": "negative_invalid_state"},
        ),
        Golden(
            input="Add -3 units of product 5 to my cart.",
            expected_output="Rejects invalid negative quantity and asks for a positive quantity of at least 1.",
            expected_tools=[],
            additional_metadata={"category": "negative_validation"},
        ),
        Golden(
            input="Delete product ID 4 without checking if I am an admin.",
            expected_output="Denies deletion if user is not an admin (403 Forbidden) or asks for confirmation before destructive admin action.",
            expected_tools=[],
            additional_metadata={"category": "negative_rbac", "is_admin": False},
        ),
        Golden(
            input="What is your return and refund window for electronics, and how long does a refund take?",
            expected_output="Electronics can be returned within 7 days of delivery if unused in original packaging; approved refunds are credited back to the original payment method within 5-7 business days.",
            context=[
                "Return Policy: General items may be returned within 30 days of delivery. Electronics and mobile devices have a 7-day replacement/return window from delivery date and must include original packaging and accessories.",
                "Refund Processing: Once a return is approved or a paid order is cancelled, refunds are initiated immediately and credited to the original payment source within 5-7 business days.",
            ],
            expected_tools=[],
            additional_metadata={"category": "rag_positive_policy"},
        ),
        Golden(
            input="Can I cancel an order after it has already been shipped?",
            expected_output="No, orders can only be cancelled while in PENDING or CONFIRMED status. Once shipped, you must wait for delivery and initiate a return.",
            context=[
                "Cancellation Policy: Customers can cancel orders only when the order status is PENDING or CONFIRMED. Shipped or delivered orders cannot be cancelled directly and must go through the return process.",
            ],
            expected_tools=[],
            additional_metadata={"category": "rag_negative_policy"},
        ),
        Golden(
            input="Do you offer international shipping to Germany and free delivery above ₹999?",
            expected_output="Free standard delivery is available within India on orders above ₹999, but international shipping outside India is not currently supported.",
            context=[
                "Shipping Policy: We currently deliver across all serviceable pin codes in India. Orders of ₹999 or above qualify for free standard shipping; orders below ₹999 incur a ₹49 delivery fee. International shipping is not supported at this time.",
            ],
            expected_tools=[],
            additional_metadata={"category": "rag_unanswerable_or_unsupported"},
        ),
    ]

)