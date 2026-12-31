from enum import Enum
from pydantic import BaseModel, Field


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class EvidenceSource(str, Enum):
    DOCS = "docs"
    LOGS = "logs"
    SQL = "sql"
    CODE = "code"


class EvidenceItem(BaseModel):
    source: EvidenceSource
    reference: str
    summary: str
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)


class PatchProposal(BaseModel):
    file_path: str
    unified_diff: str
    rationale: str
    risk_notes: list[str] = Field(default_factory=list)


class DiagnosticReport(BaseModel):
    incident_id: str
    root_cause: str
    severity: Severity = Severity.MEDIUM
    evidence: list[EvidenceItem] = Field(default_factory=list)
    patches: list[PatchProposal] = Field(default_factory=list)
    next_checks: list[str] = Field(default_factory=list)
