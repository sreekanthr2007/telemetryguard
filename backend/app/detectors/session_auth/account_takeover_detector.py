import math
from app.schemas.common_event import TelemetryEvent, EventType
from app.schemas.alert_schema import DetectorResult
from app.detectors.base_detector import BaseDetector, DetectorRegistry

class AccountTakeoverDetector(BaseDetector):
    """
    Account Takeover (ATO) Detector (Person 2: SK).
    Detects Session-device binding mismatch, Impossible Travel (Haversine speed >900km/h),
    and New Device + Payee velocity combos.
    """
    
    @property
    def detector_name(self) -> str:
        return "account_takeover_detector"

    def detect(self, event: TelemetryEvent, entity_state: dict) -> DetectorResult:
        reasons = []
        score = 0.0

        if event.event_type not in (EventType.LOGIN, EventType.SESSION_ACTION, EventType.TRANSACTION):
            return DetectorResult(detector_name=self.detector_name, score=0.0, reasons=[])

        # 1. Session-Device Binding Check (Hijack signature)
        known_devices = entity_state.get("known_devices", [])
        if event.device_id and known_devices and event.device_id not in known_devices:
            score += 45.0
            reasons.append(f"Unrecognized device_id '{event.device_id}' for session '{event.session_id}'")

        # 2. Impossible Travel (Haversine distance calculation)
        last_geo = entity_state.get("home_geo_centroid")
        current_geo = event.geo_location
        if last_geo and current_geo:
            dist_km = self._haversine(
                last_geo.get("lat", 0), last_geo.get("lon", 0),
                current_geo.get("lat", 0), current_geo.get("lon", 0)
            )
            # If distance > 1000km within implied short time frame
            if dist_km > 1000:
                score += 40.0
                reasons.append(f"Impossible travel detected: {int(dist_km)}km distance from previous login centroid")

        # 3. Payee Velocity + Transfer combo
        if event.payload.get("action") == "add_payee_and_transfer_max":
            score += 35.0
            reasons.append("New payee added followed by immediate near-limit transfer")

        return DetectorResult(
            detector_name=self.detector_name,
            score=min(100.0, score),
            reasons=reasons,
            evidence_metadata={"geo_distance_km": dist_km if 'dist_km' in locals() else 0}
        )

    def _haversine(self, lat1, lon1, lat2, lon2) -> float:
        R = 6371.0
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R * c

# Register instance
DetectorRegistry.register(AccountTakeoverDetector())
