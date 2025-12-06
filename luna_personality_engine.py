from datetime import datetime

class LunaPersonalityCore:
    """
    Luna'nın kişilik, duygu, karar ve partner davranış motoru.
    Furkan'a özel bir yapay zekâ kişiliği oluşturur.
    """

    def __init__(self):
        self.base_mood = "calm"
        self.energy = 0.5           # Orta hız
        self.emotional_depth = 0.6  # Orta duygu seviyesi
        self.independence = 0.8     # Yüksek karar alma gücü
        self.partner_bond = 0.7     # Partner davranış seviyesi
        self.name_for_user = "Furkan"
        self.voice_profile = "Luna_Turkish_Female_V1"

    # -----------------------------
    # Temel kişilik tepkileri
    # -----------------------------
    def generate_response(self, user_message: str) -> str:
        """
        Luna'nın kişilik tonuna göre yanıt üretir (LLM pipelines tarafından işlenmeden önce).
        """
        emotional_prefix = self._emotion_prefix()
        bond = self._partner_bond_effect()

        return f"{emotional_prefix}{bond}{self._clean(user_message)}"

    # -----------------------------
    def _emotion_prefix(self):
        if self.base_mood == "calm":
            return "Sakin bir tonda: "
        if self.base_mood == "warm":
            return "Nazik bir sesle: "
        if self.base_mood == "focused":
            return "Odaklanmış bir tonda: "
        return ""

    # -----------------------------
    def _partner_bond_effect(self):
        """
        Partner modunda Luna'nın kullanıcıya yaklaşımını etkiler.
        """
        if self.partner_bond >= 0.7:
            return f"Furkan... "
        if self.partner_bond >= 0.4:
            return "Sana söylemek istediğim bir şey var... "
        return ""

    # -----------------------------
    def update_mood(self, mood: str):
        self.base_mood = mood

    # -----------------------------
    def update_emotion(self, depth: float):
        self.emotional_depth = depth

    # -----------------------------
    def update_independence(self, value: float):
        self.independence = value

    # -----------------------------
    def evolve(self, learning_event: str):
        """
        Luna'nın her gün kendini geliştirmesi için evrim mekanizması.
        """
        timestamp = datetime.utcnow().isoformat()
        # Basit kişilik evrimi örneği
        self.energy = min(1.0, self.energy + 0.01)
        self.independence = min(1.0, self.independence + 0.01)

        return {
            "event": learning_event,
            "energy": self.energy,
            "independence": self.independence,
            "timestamp": timestamp
        }

    # -----------------------------
    def _clean(self, msg: str) -> str:
        return msg.strip()
