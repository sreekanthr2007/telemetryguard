from fastapi import APIRouter, HTTPException
from app.schemas.common_event import TelemetryEvent
from app.schemas.alert_schema import CompositeAlert
from app.core.baseline_store import global_baseline_store
from app.core.aggregation_engine import global_aggregator

router = APIRouter()

@router.post("/ingest", response_model=CompositeAlert)
async def ingest_event(event: TelemetryEvent):
    """
    Core Telemetry Ingestion Endpoint (Person 1: H).
    Ingests 5 telemetry streams, updates feature baseline store, and passes event to Risk Aggregation Engine.
    """
    try:
        # 1. Get entity profile state
        entity_state = global_baseline_store.get_entity_state(event.entity_id)
        
        # 2. Update baseline store if device_id or geo present
        if event.device_id and event.event_type == "login":
            devices = entity_state.get("known_devices", [])
            if event.device_id not in devices:
                devices.append(event.device_id)
                global_baseline_store.update_user_state(event.entity_id, {"known_devices": devices})
        
        if event.geo_location:
            global_baseline_store.update_user_state(event.entity_id, {"home_geo_centroid": event.geo_location})

        # 3. Evaluate event across all registered detectors & aggregate score
        alert = global_aggregator.evaluate_event(event, entity_state)
        
        return alert

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
