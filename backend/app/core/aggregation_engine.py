import uuid
from typing import List
from datetime import datetime
from app.schemas.common_event import TelemetryEvent
from app.schemas.alert_schema import CompositeAlert, DetectorResult, RiskTier, ActionType
from app.detectors.base_detector import DetectorRegistry

class RiskAggregationEngine:
    """
    Risk Aggregation & Decision Engine (Person 1: H).
    Combines individual detector scores, applies the +15 Cross-Detector Correlation Bonus,
    and maps the composite score to action tiers.
    """
    
    CORRELATION_BONUS = 15.0 # +15 score jump when 2+ detectors fire

    def evaluate_event(self, event: TelemetryEvent, entity_state: dict) -> CompositeAlert:
        detectors = DetectorRegistry.get_all()
        fired_detectors: List[DetectorResult] = []
        raw_score_sum = 0.0

        for detector in detectors:
            result = detector.detect(event, entity_state)
            if result.score > 10.0: # Fired if score exceeds baseline threshold
                fired_detectors.append(result)
                raw_score_sum += result.score

        # Check for cross-detector correlation bonus
        num_fired = len(fired_detectors)
        correlation_bonus = self.CORRELATION_BONUS if num_fired >= 2 else 0.0
        
        # Calculate composite score (capped at 100)
        composite_score = min(100.0, raw_score_sum + correlation_bonus)

        # Determine Risk Tier and Action Type
        risk_tier, action = self._determine_tier_and_action(composite_score, fired_detectors)

        return CompositeAlert(
            alert_id=f"ALT-{uuid.uuid4().hex[:8].upper()}",
            entity_id=event.entity_id,
            timestamp=datetime.utcnow(),
            composite_score=round(composite_score, 1),
            correlation_bonus=correlation_bonus,
            risk_tier=risk_tier,
            recommended_action=action,
            detectors_fired=fired_detectors
        )

    def _determine_tier_and_action(self, score: float, fired: List[DetectorResult]) -> tuple:
        # Check for report-only detectors (Insider threat, Mule AML, Synthetic Identity)
        report_only_names = {"insider_threat_detector", "mule_account_detector", "synthetic_identity_detector"}
        has_report_only = any(d.detector_name in report_only_names for d in fired)

        if has_report_only and score >= 40:
            return RiskTier.REPORT_ONLY, ActionType.COMPLIANCE_REPORT

        if score >= 85:
            return RiskTier.CRITICAL, ActionType.AUTO_BLOCK
        elif score >= 70:
            return RiskTier.HIGH, ActionType.CUSTOMER_NOTIFICATION
        elif score >= 40:
            return RiskTier.MEDIUM, ActionType.STEP_UP_AUTH
        else:
            return RiskTier.LOW, ActionType.ALLOW

global_aggregator = RiskAggregationEngine()
