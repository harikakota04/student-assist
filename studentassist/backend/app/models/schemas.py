from pydantic import BaseModel
from typing import Optional, List
from enum import Enum


class IntentType(str, Enum):
    EXPLANATION = "Explanation"
    EXAMPLE = "Example"
    DOUBT_CLARIFICATION = "Doubt Clarification"
    REVISION = "Revision"


class DifficultyLevel(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"


class StudentQuery(BaseModel):
    query: str
    student_id: Optional[str] = "anonymous"
    previous_topics: Optional[List[str]] = []


class QueryAnalysis(BaseModel):
    intent: IntentType
    topic: str
    difficulty_level: DifficultyLevel
    confidence: float
    explanation: str
    keywords: List[str]


class LearningResource(BaseModel):
    title: str
    type: str
    url: str
    difficulty: DifficultyLevel
    estimated_time: str
    description: str


class LearningPathRequest(BaseModel):
    topic: str
    difficulty_level: DifficultyLevel
    intent: IntentType
    student_id: Optional[str] = "anonymous"
    previous_topics: Optional[List[str]] = []


class LearningPath(BaseModel):
    topic: str
    topic_explanation: Optional[str] = ""
    recommended_path: List[str]
    resources: List[LearningResource]
    prerequisites: List[str]
    next_topics: List[str]
    estimated_completion: str
    personalized_tip: str


class FullAnalysisResponse(BaseModel):
    query_analysis: QueryAnalysis
    learning_path: LearningPath