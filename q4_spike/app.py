"""CampusEats status polling and SSE spike (50 simulated orders)."""
import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()
states = ["received", "cooking", "ready"]
orders = {str(i): 0 for i in range(50)}

async def simulator():
    while True:
        await asyncio.sleep(2)
        for key, state in orders.items():
            orders[key] = min(state + 1, 2)

@app.on_event("startup")
async def start_simulator():
    asyncio.create_task(simulator())

@app.get("/status")
async def status(order_id: str = "0"):
    return {"order_id": order_id, "status": states[orders.get(order_id, 0)]}

@app.get("/stream")
async def stream(order_id: str = "0"):
    async def events():
        previous = None
        while True:
            current = states[orders.get(order_id, 0)]
            if current != previous:
                yield f"data: {{\"order_id\":\"{order_id}\",\"status\":\"{current}\"}}\n\n"
                previous = current
            await asyncio.sleep(0.25)
    return StreamingResponse(events(), media_type="text/event-stream")
