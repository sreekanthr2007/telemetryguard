from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class SyntheticIdentityDetector(BaseDetector):
    """
    Synthetic Identity & Fraudulent Account Opening Detector (Person 3: SA).
    Flags fabricated identities during KYC/onboarding & dormancy-activation spikes.
    """
    @property
    def detector_name(self) -> str:
        return "synthetic_identity_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.payload.get("kyc_region_mismatch", False):
            score += 40.0
            reasons.append("KYC inconsistency: Registered state does not match phone telecom circle")

        if event.payload.get("same_device_account_count", 1) >= 4:
            score += 45.0
            reasons.append("Onboarding velocity: 4+ distinct accounts opened using the same device/IP")

        return DetectorResult(
            detector_name=self.detector_name,
            score=min(100.0, score),
            reasons=reasons
        )

DetectorRegistry.register(SyntheticIdentityDetector())
