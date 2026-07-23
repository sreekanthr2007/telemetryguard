from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class RiskTier(str, Enum):
    LOW = "low"            # 0-39
    MEDIUM = "medium"      # 40-69
    HIGH = "high"          # 70-84
    CRITICAL = "critical"  # 85-100
    REPORT_ONLY = "report_only"

class ActionType(str, Enum):
    ALLOW = "allow"
    STEP_UP_AUTH = "step_up_auth"
    CAPTCHA_CHALLENGE = "captcha_challenge"
    CUSTOMER_NOTIFICATION = "customer_notification"
    AUTO_BLOCK = "auto_block"
    AUTO_THROTTLE = "auto_throttle"
    COMPLIANCE_REPORT = "compliance_report"

class DetectorResult(BaseModel):
    detector_name: str
    score: float # 0-100
    reasons: List[str]
    evidence_metadata: Dict[str, Any] = Field(default_factory=dict)

class CompositeAlert(BaseModel):
    alert_id: str
    entity_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    composite_score: float # capped at 100
    correlation_bonus: float = 0.0 # e.g. +15 if multiple detectors fire
    risk_tier: RiskTier
    recommended_action: ActionType
    detectors_fired: List[DetectorResult]
    ai_explanation: Optional[str] = None
    status: str = "open" # open, investigating, resolved, dismissed
