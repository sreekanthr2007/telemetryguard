from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class CredentialStuffingDetector(BaseDetector):
    """
    Credential Stuffing & Brute Force Detector (Person 2: SK).
    Detects high failed-login velocity per IP spread across distinct user_ids.
    """
    @property
    def detector_name(self) -> str:
        return "credential_stuffing_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.event_type == EventType.LOGIN:
            failed_attempts = event.payload.get("failed_attempts_count", 0)
            target_users_count = event.payload.get("distinct_target_users_count", 1)

            if failed_attempts > 10 and target_users_count > 5:
                score = 85.0
                reasons.append(f"High-velocity login spraying: {failed_attempts} failures across {target_users_count} accounts from IP {event.ip_address}")

        return DetectorResult(
            detector_name=self.detector_name,
            score=score,
            reasons=reasons
        )

DetectorRegistry.register(CredentialStuffingDetector())
