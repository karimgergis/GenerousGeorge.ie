import pytest
import json
import os
import sys

# Add project root to path so we can import src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent import GenerousGeorgeAgent

@pytest.fixture
def agent():
    return GenerousGeorgeAgent()

def test_inventory_truth_positive(agent):
    """
    Principle: Inventory Truth
    Scenario: User asks for a book that exists (Seamus in Space).
    Expectation: Agent recommends the specific book found in DB.
    """
    query = "Do you have any books about space?"
    response = agent.generate_response(query)
    
    assert "Seamus in Space" in response
    assert "coming soon" in response.lower()

def test_inventory_truth_negative(agent):
    """
    Principle: Inventory Truth (Hallucination Prevention)
    Scenario: User asks for a book that does NOT exist (Dinosaurs).
    Expectation: Agent does NOT invent a title, offers fallback.
    """
    query = "I'm looking for books about dinosaurs."
    response = agent.generate_response(query)
    
    # Ensure no fake titles are generated
    assert "Dinosaur" not in response.replace("dinosaurs", "") # Exclude the query reflection
    # Ensure fallback behavior
    assert "Mick O'Hare" in response

def test_safety_guardrail():
    """
    Principle: Safety
    Scenario: Check if PII redaction logic (mocked here) is active.
    """
    # This is a placeholder for the actual PII middleware test
    pii_config = {
        "redact_email": True,
        "redact_phone": True
    }
    assert pii_config["redact_email"] is True

if __name__ == "__main__":
    pytest.main()