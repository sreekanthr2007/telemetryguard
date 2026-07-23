from app.schemas.alert_schema import CompositeAlert

class LLMNarrativeService:
    """
    LLM Plain-English Alert Narrative Generator (Person 1 / Person 4: H / D).
    Converts raw detector signals and correlation bonuses into human-readable SOC summaries.
    """
    def generate_narrative(self, alert: CompositeAlert) -> str:
        if not alert.detectors_fired:
            return "No threats detected. System operating within normal behavioral baseline."

        detectors_list = ", ".join([d.detector_name.replace("_detector", "").upper() for d in alert.detectors_fired])
        reasons_text = " | ".join([f"{r}" for d in alert.detectors_fired for r in d.reasons])

        narrative = f"Threat Alert ({alert.risk_tier.value.upper()}): Flagged by [{detectors_list}] with composite risk score of {alert.composite_score}/100."
        
        if alert.correlation_bonus > 0:
            narrative += f" Multi-stream correlation bonus (+{int(alert.correlation_bonus)}) applied due to simultaneous cross-layer signals."

        narrative += f" Specific evidence: {reasons_text}."

        if alert.risk_tier.value == "report_only":
            narrative += " [Policy Notice]: Fact-based report compiled for human supervisory review. No automated verdict or accusation drawn."

        return narrative

llm_service = LLMNarrativeService()
