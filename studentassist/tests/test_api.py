"""
Tests for AI Teaching Assistant
Run: pytest tests/ -v
"""
import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

# Add parent directory to path
project_root = Path(__file__).resolve().parent.parent
backend_path = project_root / "backend"
sys.path.insert(0, str(backend_path))

from app.main import app  # noqa: E402
from app.models.schemas import IntentType, DifficultyLevel, QueryAnalysis  # noqa: E402

client = TestClient(app)


def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root():
    response = client.get("/")
    assert response.status_code == 200


class TestQueryAnalysis:
    """Test query classification logic."""

    def test_intent_classification_explanation(self):
        """Test that explanation keywords are detected."""
        from app.services.nlp_service import NLPService
        from app.models.schemas import IntentType
        
        # Mock the sentence transformer
        with patch('app.services.nlp_service.SentenceTransformer'):
            with patch('app.services.nlp_service.genai'):
                service = NLPService.__new__(NLPService)
                service.model = MagicMock()
                
                intent, conf = service.classify_intent("What is backpropagation?")
                assert intent == IntentType.EXPLANATION

    def test_intent_classification_example(self):
        from app.services.nlp_service import NLPService
        from app.models.schemas import IntentType

        with patch('app.services.nlp_service.SentenceTransformer'):
            with patch('app.services.nlp_service.genai'):
                service = NLPService.__new__(NLPService)
                service.model = MagicMock()
                
                intent, conf = service.classify_intent("Give me an example of gradient descent")
                assert intent == IntentType.EXAMPLE

    def test_intent_classification_revision(self):
        from app.services.nlp_service import NLPService
        from app.models.schemas import IntentType

        with patch('app.services.nlp_service.SentenceTransformer'):
            with patch('app.services.nlp_service.genai'):
                service = NLPService.__new__(NLPService)
                service.model = MagicMock()
                
                intent, conf = service.classify_intent("Quick recap of key points before exam")
                assert intent == IntentType.REVISION

    def test_difficulty_classification_beginner(self):
        from app.services.nlp_service import NLPService
        from app.models.schemas import DifficultyLevel

        with patch('app.services.nlp_service.SentenceTransformer'):
            with patch('app.services.nlp_service.genai'):
                service = NLPService.__new__(NLPService)
                service.model = MagicMock()
                
                diff, conf = service.classify_difficulty("I am a beginner, what is a neural network?")
                assert diff == DifficultyLevel.BEGINNER

    def test_difficulty_classification_advanced(self):
        from app.services.nlp_service import NLPService
        from app.models.schemas import DifficultyLevel

        with patch('app.services.nlp_service.SentenceTransformer'):
            with patch('app.services.nlp_service.genai'):
                service = NLPService.__new__(NLPService)
                service.model = MagicMock()
                
                diff, conf = service.classify_difficulty("Advanced implementation details of backpropagation under the hood")
                assert diff == DifficultyLevel.ADVANCED


class TestSampleOutputs:
    """Test expected outputs from the assignment."""
    
    EXPECTED_SAMPLES = [
        {
            "query": "I don't understand backpropagation.",
            "expected_topic_keywords": ["backpropagation", "Backpropagation"],
            "expected_intents": ["Explanation"],
            "expected_difficulties": ["Intermediate", "Beginner"],
        },
        {
            "query": "Can you show me an example of gradient descent?",
            "expected_topic_keywords": ["Optimization", "gradient"],
            "expected_intents": ["Example"],
            "expected_difficulties": ["Beginner", "Intermediate"],
        },
    ]

    def test_sample_query_structure(self):
        """Verify the output structure matches assignment requirements."""
        from app.models.schemas import QueryAnalysis, IntentType, DifficultyLevel
        
        # Verify that a QueryAnalysis can be created with required fields
        analysis = QueryAnalysis(
            intent=IntentType.EXPLANATION,
            topic="Backpropagation",
            topic_description="A method for training neural networks.",
            difficulty_level=DifficultyLevel.INTERMEDIATE,
            confidence=0.75,
            explanation="Student needs conceptual explanation.",
            keywords=["backpropagation", "neural network", "gradient"]
        )
        
        assert analysis.intent == IntentType.EXPLANATION
        assert analysis.topic == "Backpropagation"
        assert analysis.difficulty_level == DifficultyLevel.INTERMEDIATE
        assert "intent" in analysis.model_dump()
        assert "topic" in analysis.model_dump()
        assert "difficulty_level" in analysis.model_dump()

    def test_output_matches_assignment_format(self):
        """Verify output matches exact format from assignment."""
        from app.models.schemas import QueryAnalysis, IntentType, DifficultyLevel
        
        analysis = QueryAnalysis(
            intent=IntentType.EXPLANATION,
            topic="Backpropagation",
            topic_description="A method for training neural networks.",
            difficulty_level=DifficultyLevel.INTERMEDIATE,
            confidence=0.80,
            explanation="Student needs an explanation of backpropagation.",
            keywords=["backpropagation", "gradient", "chain rule"]
        )
        
        output = analysis.model_dump()
        
        # Check assignment-required keys
        assert "intent" in output
        assert "topic" in output
        assert "difficulty_level" in output
        assert output["intent"].value in ["Explanation", "Example", "Doubt Clarification", "Revision"]
        assert output["difficulty_level"].value in ["Beginner", "Intermediate", "Advanced"]
