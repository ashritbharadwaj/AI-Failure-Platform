from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class IncidentSeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class IncidentStatus(str, Enum):
    OPEN = "open"
    INVESTIGATING = "investigating"
    RESOLVED = "resolved"


class IncidentRecord(BaseModel):
    incident_id: str

    title: str

    description: str

    severity: IncidentSeverity

    status: IncidentStatus

    detected_at: datetime

    ground_truth_root_cause: str