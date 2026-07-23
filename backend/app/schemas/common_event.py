from enum import Enum
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class EventType(str, Enum):
    LOGIN = "login"
    SESSION_ACTION = "session_action"
    TRANSACTION = "transaction"
    APPROVAL = "approval"
    API_REQUEST = "api_request"

class TelemetryEvent(BaseModel):
    event_id: str = Field(..., description="Unique event identifier")
    event_type: EventType = Field(..., description="Type of telemetry stream")
    entity_id: str = Field(..., description="Target user_id, account_id, analyst_id, or api_key_id")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    device_id: Optional[str] = None
    ip_address: Optional[str] = None
    geo_location: Optional[Dict[str, Any]] = None # {lat, lon, city, country}
    session_id: Optional[str] = None
    payload: Dict[str, Any] = Field(default_factory=dict)
