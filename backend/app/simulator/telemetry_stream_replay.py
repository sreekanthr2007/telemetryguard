from fastapi import APIRouter, HTTPException
from app.schemas.common_event import TelemetryEvent
from app.simulator.scenario_definitions import SCENARIO_DEFINITIONS
from app.core.ingestion_service import ingest_event
from app.explanation.llm_narrative_service import llm_service

router = APIRouter()

@router.get("/scenarios")
def get_scenarios():
    """List available demo scenarios"""
    return [{"id": k, "name": v["name"]} for k, v in SCENARIO_DEFINITIONS.items()]

@router.post("/trigger/{scenario_id}")
async def trigger_scenario(scenario_id: str):
    """Trigger a pre-scripted attack scenario replay for live demo"""
    if scenario_id not in SCENARIO_DEFINITIONS:
        raise HTTPException(status_code=404, detail="Scenario ID not found")

    scenario = SCENARIO_DEFINITIONS[scenario_id]
    alerts = []

    for raw_event in scenario["events"]:
        event = TelemetryEvent(**raw_event)
        alert = await ingest_event(event)
        
        # Attach LLM narrative explanation
        alert.ai_explanation = llm_service.generate_narrative(alert)
        alerts.append(alert)

    return {"scenario": scenario["name"], "alerts": alerts}
