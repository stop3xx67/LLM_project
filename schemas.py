from pydantic import BaseModel, Field
from typing import Literal


class TextAnalysis(BaseModel):
    summary: str = Field(max_length=200)
    category: str
    sentiment: Literal['positive', 'neutral', 'negative']
    key_points: list[str] = Field(min_length=3, max_length=3)
    final_answer: str = Field(max_length=1000)


class ClassificationResult(BaseModel):
    category: Literal[
        'support',
        'feedback',
        'complaint',
        'sales',
        'general_question'
    ]
    intent: str


class MeaningResult(BaseModel):
    main_topic: str
    user_need: str
    important_details: list[str] = Field(min_length=2, max_length=5)


class StructuredFields(BaseModel):
    summary: str
    category: Literal[
        'support',
        'feedback',
        'complaint',
        'sales',
        'general_question'
    ]
    intent: str
    sentiment: Literal[
        'positive',
        'neutral',
        'negative'
        ]
    key_points: list[str]


class FinalAnswer(BaseModel):
    final_answer: str = Field(max_length=1000)


class CheckAnswer(BaseModel):
    is_valid: bool
    issues: list[str]