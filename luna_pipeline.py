import asyncio
from audio.input_engine import input_engine
from audio.voice_engine import voice_engine
from core.response_orchestrator import response_orchestrator
from core.conversation_engine import conversation_engine
from evolution.self_evolution_engine import evolution_engine

class LunaPipeline:
    """
    Luna V4 Ana Pipeline.
    Tüm modülleri (Ses, LLM, Araçlar, Evrim) tek bir akışta birleştirir.
    """
    def __init__(self):
        print("🚀 Luna Pipeline başlatılıyor...")

    async def start_interactive_session(self):
        """
        Sesli ve etkileşimli oturumu başlatır.
        """
        print("🌙 Luna dinliyor... (Sesli mod)")
        # Input engine sürekli dinleme modunda başlar
        # Gelen ses -> Metin -> Response Orchestrator -> Ses çıkışı
        await input_engine.listen_forever()

    async def run_text_mode(self):
        """
        Sadece metin tabanlı test modu.
        """
        print("📝 Luna Metin Modu (Çıkış için 'q').")
        while True:
            user_input = input("Sen: ")
            if user_input.lower() == 'q':
                break
            
            # Response orchestrator üzerinden yanıt al
            # Bu orchestrator; LLM, Tool ve Personality katmanlarını yönetir
            response = await response_orchestrator.handle(user_input)
            
            print(f"Luna: {response}")
            # İsteğe bağlı: Metin modunda da sesli okuma yapılabilir
            # await voice_engine.speak(response)

    async def run_daily_evolution(self):
        """
        Günlük evrim sürecini tetikler.
        """
        await evolution_engine.daily_full_evolution()

# Singleton
luna_pipeline = LunaPipeline()
