from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime
from enum import Enum


class LogAnalysisRequest(BaseModel):
    log_text: str = Field(min_length=20, max_length=20000)


class LogAnalysisResponse(BaseModel):
    severity: Literal["low", "medium", "high", "critical", "unknown"]
    category: str
    summary: str
    likely_root_cause: str
    possible_causes: list[str]
    recommended_actions: list[str]
    evidence: list[str]
    confidence: Literal["low", "medium", "high"]


class IncidentResponse(BaseModel):
    id: int
    log_text: str
    analysis: LogAnalysisResponse
    created_at: datetime


class PaginatedIncidentResponse(BaseModel):
    items: list[IncidentResponse]
    total: int
    limit: int
    offset: int


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"
    unknown = "unknown"
