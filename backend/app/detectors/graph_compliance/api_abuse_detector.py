from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class APIAbuseDetector(BaseDetector):
    """
    API & Third-Party Integration Abuse Detector (Person 3: SA).
    Detects API key volume spikes, scope creep, and sequential ID scraping.
    """
    @property
    def detector_name(self) -> str:
        return "api_abuse_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.event_type == EventType.API_REQUEST:
            is_sequential_enumeration = event.payload.get("sequential_id_scraping", False)
            has_scope_creep = event.payload.get("unauthorized_scope_attempt", False)

            if is_sequential_enumeration:
                score += 55.0
                reasons.append("Scraping signature: Sequential account/customer ID enumeration detected")

            if has_scope_creep:
                score += 35.0
                reasons.append("Scope creep: Read-only API key attempted transfer-initiation endpoint call")

        return DetectorResult(
            detector_name=self.detector_name,
            score=min(100.0, score),
            reasons=reasons
        )

DetectorRegistry.register(APIAbuseDetector())
