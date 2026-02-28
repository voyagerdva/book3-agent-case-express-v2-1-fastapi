import asyncio
import time
from fastapi import FastAPI

# [CUSTOM] имитация дорогого ресурса
class ExpensiveClient:
    def __init__(self) -> None:
        self.createdAt = time.time()

    async def warmup(self) -> None:
        print("[CUSTOM] warmup START", time.time())
        await asyncio.sleep(5)  # <- поставь 5 секунд для теста
        print("[CUSTOM] warmup END", time.time())

app = FastAPI()

@app.get("/bad")
async def badEndpoint() -> dict:
    print("[CUSTOM] endpoint START", time.time())
    client = ExpensiveClient()
    await client.warmup()
    print("[CUSTOM] endpoint END", time.time())
    return {
        "ok": True,
        "marker": "NEW_CODE_5S_SLEEP",
        "client_created_at": client.createdAt,
    }

def runApp() -> None:
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

if __name__ == "__main__":
    runApp()