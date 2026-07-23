import random
from typing import List, Dict, Any

class SyntheticEntityGenerator:
    """
    Synthetic Entity Generator (Person 4: D).
    Generates realistic user profiles, accounts, analysts, and API keys for Phase 0 testing.
    """
    def generate_entities(self) -> Dict[str, Any]:
        users = [f"USER_{100 + i}" for i in range(30)]
        accounts = [f"ACC_{5000 + i}" for i in range(30)]
        analysts = [f"ANALYST_{i + 1}" for i in range(10)]
        api_keys = [f"API_KEY_{i + 1}" for i in range(10)]

        return {
            "users": users,
            "accounts": accounts,
            "analysts": analysts,
            "api_keys": api_keys
        }

generator = SyntheticEntityGenerator()
