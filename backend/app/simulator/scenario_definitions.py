from typing import Dict, List, Any

SCENARIO_DEFINITIONS: Dict[str, Dict[str, Any]] = {
    "ATO_HIJACK": {
        "name": "Account Takeover (ATO) - Session Hijack & Impossible Travel",
        "entity_id": "USER_101",
        "events": [
            {
                "event_id": "EVT_ATO_1",
                "event_type": "login",
                "entity_id": "USER_101",
                "device_id": "DEV_UNRECOGNIZED_999",
                "ip_address": "185.220.101.5",
                "geo_location": {"lat": 55.7558, "lon": 37.6173, "city": "Moscow", "country": "RU"},
                "session_id": "SESS_101",
                "payload": {"action": "add_payee_and_transfer_max"}
            }
        ]
    },
    "CREDENTIAL_STUFFING": {
        "name": "Credential Stuffing / Password Spraying",
        "entity_id": "IP_198.51.100.42",
        "events": [
            {
                "event_id": "EVT_STUFF_1",
                "event_type": "login",
                "entity_id": "USER_102",
                "ip_address": "198.51.100.42",
                "payload": {"failed_attempts_count": 45, "distinct_target_users_count": 15}
            }
        ]
    },
    "MULE_CIRCULAR_FLOW": {
        "name": "Mule Network - Circular Money Laundering (A -> B -> C -> A)",
        "entity_id": "ACC_5001",
        "events": [
            {
                "event_id": "EVT_MULE_1",
                "event_type": "transaction",
                "entity_id": "ACC_5001",
                "payload": {"sender_account": "ACC_5001", "receiver_account": "ACC_5002", "amount": 250000}
            },
            {
                "event_id": "EVT_MULE_2",
                "event_type": "transaction",
                "entity_id": "ACC_5002",
                "payload": {"sender_account": "ACC_5002", "receiver_account": "ACC_5003", "amount": 249000}
            },
            {
                "event_id": "EVT_MULE_3",
                "event_type": "transaction",
                "entity_id": "ACC_5003",
                "payload": {"sender_account": "ACC_5003", "receiver_account": "ACC_5001", "amount": 248000}
            }
        ]
    },
    "INSIDER_RUBBER_STAMP": {
        "name": "Insider Threat - Fast High-Risk Approval Rubber-Stamping",
        "entity_id": "ANALYST_3",
        "events": [
            {
                "event_id": "EVT_INSIDER_1",
                "event_type": "approval",
                "entity_id": "ANALYST_3",
                "payload": {"review_duration_seconds": 2, "approved_high_risk_flag": True}
            }
        ]
    },
    "CORRELATION_BONUS": {
        "name": "Cross-Stream Correlation Bonus (ATO + Mule Circular Flow)",
        "entity_id": "USER_105",
        "events": [
            {
                "event_id": "EVT_CORR_1",
                "event_type": "login",
                "entity_id": "USER_105",
                "device_id": "DEV_UNKNOWN_777",
                "payload": {"action": "add_payee_and_transfer_max"}
            },
            {
                "event_id": "EVT_CORR_2",
                "event_type": "transaction",
                "entity_id": "USER_105",
                "payload": {"sender_account": "USER_105", "receiver_account": "ACC_5002", "amount": 500000}
            }
        ]
    }
}
