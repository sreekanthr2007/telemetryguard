from typing import List, Dict, Any

class FactEvidenceReporter:
    """
    Non-Accusatory Fact Sheet Generator for Compliance Review (Person 3: SA).
    Generates structured, objective facts for Insider Threat, Mule/AML, and Synthetic Identity cases.
    """
    def generate_fact_sheet(self, case_type: str, entity_id: str, evidence_items: List[str]) -> Dict[str, Any]:
        return {
            "case_type": case_type,
            "entity_id": entity_id,
            "policy_disclaimer": "This report compiles objective, verifiable telemetry facts. No conclusion of misconduct or intent is asserted. Designed for human compliance officer review.",
            "evidence_trail": evidence_items,
            "recommended_action": "Route to Compliance Review / FIU-IND STR Filing evaluation."
        }

fact_reporter = FactEvidenceReporter()
