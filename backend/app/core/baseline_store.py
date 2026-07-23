import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("SUPABASE_ANON_KEY", "")

supabase_client = None
if SUPABASE_URL and SUPABASE_KEY:
    try:
        from supabase import create_client
        supabase_client = create_client(SUPABASE_URL, SUPABASE_KEY)
        print("[Supabase] Successfully initialized Supabase Client")
    except Exception as e:
        print(f"[Supabase] Client init warning: {e}")

class FeatureBaselineStore:
    """
    Supabase-backed Feature Baseline Store (Person 1: H).
    Maintains entity profile state in Supabase PostgreSQL `entity_baselines` table with in-memory caching.
    """
    def __init__(self):
        self._memory_cache: Dict[str, Dict[str, Any]] = {}

    def get_entity_state(self, entity_id: str) -> Dict[str, Any]:
        """Fetch entity state profile from Supabase (or memory fallback)"""
        if supabase_client:
            try:
                res = supabase_client.table("entity_baselines").select("profile_data").eq("entity_id", entity_id).execute()
                if res.data and len(res.data) > 0:
                    return res.data[0].get("profile_data", {})
            except Exception as e:
                print(f"[Supabase Error] Fetch entity_state: {e}")

        return self._memory_cache.get(entity_id, {})

    def update_entity_state(self, entity_id: str, entity_type: str, updates: Dict[str, Any]):
        current = self.get_entity_state(entity_id)
        current.update(updates)
        self._memory_cache[entity_id] = current

        if supabase_client:
            try:
                supabase_client.table("entity_baselines").upsert({
                    "entity_id": entity_id,
                    "entity_type": entity_type,
                    "profile_data": current
                }).execute()
            except Exception as e:
                print(f"[Supabase Error] Upsert entity_state: {e}")

    def update_user_state(self, user_id: str, updates: Dict[str, Any]):
        self.update_entity_state(user_id, "user", updates)

    def update_account_state(self, account_id: str, updates: Dict[str, Any]):
        self.update_entity_state(account_id, "account", updates)

global_baseline_store = FeatureBaselineStore()
