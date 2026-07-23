from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class CardNotPresentFraudDetector(BaseDetector):
    """
    Card-Not-Present (CNP) Fraud Detector (Person 2: SK).
    Detects small card-testing velocity across merchants & merchant category anomalies.
    """
    @property
    def detector_name(self) -> str:
        return "cnp_fraud_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.event_type == EventType.TRANSACTION:
            amount = event.payload.get("amount", 0)
            is_card_testing = event.payload.get("card_testing_sequence", False)
            merchant_category = event.payload.get("merchant_category")

            if is_card_testing:
                score += 65.0
                reasons.append("Card-testing sequence detected: multiple low-value attempts across distinct online merchants")

            if merchant_category == "high_risk_gambling" and amount > 500:
                score += 30.0
                reasons.append(f"Sudden shift to high-risk merchant category '{merchant_category}' ($ {amount})")

        return DetectorResult(
            detector_name=self.detector_name,
            score=min(100.0, score),
            reasons=reasons
        )

DetectorRegistry.register(CardNotPresentFraudDetector())
