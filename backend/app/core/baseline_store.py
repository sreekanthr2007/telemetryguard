from typing import Dict, Any, Optional

class FeatureBaselineStore:
    """
    In-Memory Feature Baseline Store (Person 1: H).
    Maintains rolling state profiles for users, accounts, analysts, and API keys.
    """
    def __init__(self):
        self.user_baselines: Dict[str, Dict[str, Any]] = {}
        self.account_baselines: Dict[str, Dict[str, Any]] = {}
        self.analyst_baselines: Dict[str, Dict[str, Any]] = {}
        self.api_baselines: Dict[str, Dict[str, Any]] = {}

    def get_entity_state(self, entity_id: str) -> Dict[str, Any]:
        """Fetch combined entity state profile"""
        profile = {}
        if entity_id in self.user_baselines:
            profile.update(self.user_baselines[entity_id])
        if entity_id in self.account_baselines:
            profile.update(self.account_baselines[entity_id])
        if entity_id in self.analyst_baselines:
            profile.update(self.analyst_baselines[entity_id])
        if entity_id in self.api_baselines:
            profile.update(self.api_baselines[entity_id])
        return profile

    def update_user_state(self, user_id: str, updates: Dict[str, Any]):
        if user_id not in self.user_baselines:
            self.user_baselines[user_id] = {
                "known_devices": [],
                "home_geo_centroid": None,
                "avg_transaction_amount": 0.0,
                "p95_transaction_amount": 0.0,
                "last_login": None
            }
        self.user_baselines[user_id].update(updates)

    def update_account_state(self, account_id: str, updates: Dict[str, Any]):
        if account_id not in self.account_baselines:
            self.account_baselines[account_id] = {
                "in_degree": 0,
                "out_degree": 0,
                "counterparties": set(),
                "account_age_days": 30
            }
        self.account_baselines[account_id].update(updates)

global_baseline_store = FeatureBaselineStore()
