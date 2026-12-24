from pydantic import BaseModel, Field
from typing import Literal


class TextAnalysis(BaseModel):
    summary: str
    category: str
    sentiment: Literal['positive', 'neutral', 'negative']
    key_points: list[str] = Field(min_length=3, max_length=3)
    final_answer: str


class ClassificationResult(BaseModel):
    category: Literal[
        'support',
        'feedback',
        'complaint',
        'sales',
        'general_question'
    ]
    intent: str