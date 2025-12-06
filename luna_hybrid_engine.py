import random
from datetime import datetime


class LunaHybridEngine:
    """
    Luna'nın Online + Offline + Hybrid çalışma motoru.

    Online → GPT-4.1, GPT-4o, Gemini 2.0 Flash/Pro (internet varsa)
    Offline → Yerel reasoning + davranış analizi (internet yoksa)
    Hybrid → Duruma göre ikisini birden harmanlar
    """

    def __init__(self, memory, personality):
        self.memory = memory
        self.personality = personality
        self.mode = "hybrid"  # online / offline / hybrid

    # ----------------------------------------------------
    def process(self, text: str) -> str:
        """
        Kullanıcı mesajı pipeline'dan geçtikten sonra
        hibrit motor tarafından işlenir.
        """

        if self.mode == "offline":
            return self._offline_reasoning(text)

        if self.mode == "online":
            return self._online_reasoning(text)

        # hybrid
        return self._hybrid_reasoning(text)

    # ----------------------------------------------------
    def _offline_reasoning(self, text: str) -> str:
        """
        İnternet yokken Luna'nın lokal akıl yürütmesi.
        """
        response = (
            f"Sistem çevrimdışı. "
            f"Düşünerek yanıtlıyorum Furkan: "
            f"{self._local_thought(text)}"
        )

        # offline öğrenme kaydı al
        self.memory.add_offline_learning({"input": text, "output": response})

        return response

    # ----------------------------------------------------
    def _online_reasoning(self, text: str) -> str:
        """
        İnternet varsa ileri düzey modelleri çalıştırmak için yer.
        Bu örnekte simüle ediliyor; gerçek API bağlantısı pipeline tarafında yapılacak.
        """
        simulated = f"[ONLINE-AI] Furkan, bunu güçlü modellerle analiz ettim: {text}"
        return simulated

    # ----------------------------------------------------
    def _hybrid_reasoning(self, text: str) -> str:
        """
        Hem online hem offline kararları birleştir.
        Basit bir karar mekanizması örneği:
        """

        if random.random() > 0.5:
            # hafif kişilik etkisi ve online yanıt karışımı
            return self._online_reasoning(text)
        else:
            # düşünme gerektiren mesajlarda offline motor
            return self._offline_reasoning(text)

    # ----------------------------------------------------
    def _local_thought(self, text: str) -> str:
        """
        Luna'nın kendi içinde düşünmesini simüle eden basit bir fonksiyon.
        """
        return (
            f"{text} üzerine düşündüm ve "
            f"mantıksal bir yaklaşım geliştirdim."
        )
