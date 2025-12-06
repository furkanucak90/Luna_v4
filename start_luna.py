import asyncio
from luna_pipeline import pipeline


async def main():
    print("\n🌙 Luna Asistan Başlatılıyor...\n")
    await pipeline.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🟥 Kullanıcı tarafından durduruldu.")
        pipeline.stop()
