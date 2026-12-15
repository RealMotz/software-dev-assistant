import pytest


@pytest.fixture
def valid_prd_data() -> dict:
    return {
        "introduction": "An online dessert store.",
        "objectives": ["Allow customers to purchase desserts online."],
        "use_cases": [
            {
                "id": "UC-001",
                "name": "Guest checkout",
                "actor": "Customer",
                "description": "Purchase without registering.",
            }
        ],
        "user_stories": [
            {
                "id": "US-001",
                "title": "Purchase without an account",
                "use_case_id": "UC-001",
                "statement": (
                    "As a customer, I want to purchase without "
                    "registering, so that I can check out quickly."
                ),
                "acceptance_criteria": [
                    "Customers can access checkout without logging in."
                ],
            }
        ],
        "pending_questions": [],
    }
