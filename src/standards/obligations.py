
from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List, Dict

class Obligation(BaseModel):
    id: str
    text: str
    rationale: str | None = None

class Control(BaseModel):
    id: str
    title: str
    description: str
    category: str
    required_evidence: List[str] = Field(default_factory=list)
    check_logic: str  # human-readable; mapped to concrete checks in cicd/checks/

class CompilationResult(BaseModel):
    standard: str
    obligations: List[Obligation] = Field(default_factory=list)
    controls: List[Control] = Field(default_factory=list)

class ControlGraphExport(BaseModel):
    nodes: List[Dict]
    edges: List[Dict]

