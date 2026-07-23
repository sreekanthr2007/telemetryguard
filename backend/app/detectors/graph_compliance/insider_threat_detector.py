from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class InsiderThreatDetector(BaseDetector):
    """
    Insider Threat & Privileged Access Misuse Detector (Person 3: SA).
    Surfaces analyst approval pattern deviations without making accusations.
    """
    @property
    def detector_name(self) -> str:
        return "insider_threat_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.event_type == EventType.APPROVAL:
            review_duration_sec = event.payload.get("review_duration_seconds", 60)
            flagged_item_approved = event.payload.get("approved_high_risk_flag", False)
            peer_avg_duration = 45.0

            if flagged_item_approved and review_duration_sec < 5.0:
                score += 70.0
                reasons.append(f"Rubber-stamping signature: Analyst approved high-risk item in {review_duration_sec}s (peer avg: {peer_avg_duration}s)")

        return DetectorResult(
            detector_name=self.detector_name,
            score=min(100.0, score),
            reasons=reasons
        )

DetectorRegistry.register(InsiderThreatDetector())
