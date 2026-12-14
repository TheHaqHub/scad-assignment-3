"""CampusEats booking endpoint comparison: synchronous vs queued confirmation."""
from queue import Queue
from threading import Thread
from time import sleep
from fastapi import FastAPI

app = FastAPI(title="CampusEats booking spike")
jobs: Queue = Queue()

def confirm_worker():
    while True:
        job = jobs.get()
        try:
            sleep(0.3)  # stand-in for the slow confirmation operation
        finally:
            jobs.task_done()

Thread(target=confirm_worker, daemon=True).start()

@app.post("/v1/bookings")
def book_inline():
    sleep(0.3)
    return {"status": "confirmed"}

@app.post("/v2/bookings")
def book_queued():
    jobs.put({"kind": "confirm"})
    return {"status": "received"}
