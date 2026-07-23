from fastapi import APIRouter, HTTPException
from app.schemas.common_event import TelemetryEvent
from app.schemas.alert_schema import CompositeAlert
from app.core.baseline_store import global_baseline_store, supabase_client
from app.core.aggregation_engine import global_aggregator

router = APIRouter()

@router.post("/ingest", response_model=CompositeAlert)
async def ingest_event(event: TelemetryEvent):
    """
    Core Telemetry Ingestion Endpoint (Person 1: H).
    Persists incoming events and alerts to Supabase PostgreSQL database.
    """
    try:
        # 1. Persist raw telemetry event to Supabase
        if supabase_client:
            try:
                supabase_client.table("telemetry_events").insert({
                    "event_id": event.event_id,
                    "event_type": event.event_type.value,
                    "entity_id": event.entity_id,
                    "timestamp": event.timestamp.isoformat(),
                    "device_id": event.device_id,
                    "ip_address": event.ip_address,
                    "geo_location": event.geo_location,
                    "session_id": event.session_id,
                    "payload": event.payload
                }).execute()
            except Exception as e:
                print(f"[Supabase Error] Insert telemetry_event: {e}")

        # 2. Get entity profile state
        entity_state = global_baseline_store.get_entity_state(event.entity_id)
        
        # 3. Update baseline store if device_id or geo present
        if event.device_id and event.event_type.value == "login":
            devices = entity_state.get("known_devices", [])
            if event.device_id not in devices:
                devices.append(event.device_id)
                global_baseline_store.update_user_state(event.entity_id, {"known_devices": devices})
        
        if event.geo_location:
            global_baseline_store.update_user_state(event.entity_id, {"home_geo_centroid": event.geo_location})

        # 4. Evaluate event across all registered detectors & aggregate score
        alert = global_aggregator.evaluate_event(event, entity_state)
        
        # 5. Persist composite alert to Supabase
        if supabase_client:
            try:
                supabase_client.table("composite_alerts").insert({
                    "alert_id": alert.alert_id,
                    "entity_id": alert.entity_id,
                    "timestamp": alert.timestamp.isoformat(),
                    "composite_score": alert.composite_score,
                    "correlation_bonus": alert.correlation_bonus,
                    "risk_tier": alert.risk_tier.value,
                    "recommended_action": alert.recommended_action.value,
                    "detectors_fired": [d.model_dump() for d in alert.detectors_fired],
                    "ai_explanation": alert.ai_explanation,
                    "status": alert.status
                }).execute()
            except Exception as e:
                print(f"[Supabase Error] Insert composite_alert: {e}")

        return alert

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
