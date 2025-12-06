import json
import os
from datetime import datetime


class LunaMemory:
    """
    Luna'nın uzun süreli hafızası:
    - konuşma geçmişi
    - partner bağı hafızası
    - offline öğrenme
    - günlük evrim kayıtları
    - kalıcı insan benzeri hatırlama
    """

    MEMORY_FILE = "memory/memory_storage.json"

    def __init__(self):
        self.data = {
            "history": [],
            "evolution": [],
            "offline_learning": [],
            "partner_bond": {
                "name": "Furkan",
                "trust": 0.7,
                "connection": 0.65,
            }
        }

        self._load()

    # ----------------------------------------------------
    def _load(self):
        if os.path.exists(self.MEMORY_FILE):
            try:
                with open(self.MEMORY_FILE, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
            except:
                pass  # bozuk dosya olsa bile sistemi durdurma

    # ----------------------------------------------------
    def _save(self):
        os.makedirs("memory", exist_ok=True)
        with open(self.MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    # ----------------------------------------------------
    def add_entry(self, role: str, text: str):
        entry = {
            "role": role,
            "text": text,
            "timestamp": datetime.utcnow().isoformat()
        }
        self.data["history"].append(entry)
        self._save()

    # ----------------------------------------------------
    def add_evolution_event(self, event: dict):
        self.data["evolution"].append(event)
        self._save()

    # ----------------------------------------------------
    def add_offline_learning(self, item: dict):
        self.data["offline_learning"].append({
            "timestamp": datetime.utcnow().isoformat(),
            "data": item
        })
        self._save()

    # ----------------------------------------------------
    def strengthen_bond(self, amount: float = 0.01):
        """Partner bağı gelişir."""
        self.data["partner_bond"]["connection"] = min(
            1.0,
            self.data["partner_bond"]["connection"] + amount
        )
        self._save()

    # ----------------------------------------------------
    def get_recent(self, n: int = 10):
        return self.data["history"][-n:]
