# Software Construction and Development — Assignment 3

Submission materials for Q1–Q5 are in [`Assignment3_Solution.md`](Assignment3_Solution.md). Runnable FastAPI/Locust spikes are in `q3_spike/` and `q4_spike/`.

Code repository: https://github.com/TheHaqHub/scad-assignment-3

For copyable PowerShell commands, screenshot instructions, AI transcript evidence, and GitHub setup, see [`SUBMISSION_GUIDE.md`](SUBMISSION_GUIDE.md).

## Run the spikes

Use Python 3.10+ in separate terminals. Install `fastapi`, `uvicorn`, and `locust` (`python -m pip install fastapi uvicorn locust`). Start the relevant app with `uvicorn app:app --port 8000` from its folder.

Q3, separately for each endpoint and each user count:

```powershell
$env:ENDPOINT='/v1/bookings' # change to /v2/bookings for the other variant
python -m locust -f locustfile.py --host http://127.0.0.1:8000 --users 100 --spawn-rate 10 --run-time 60s --headless --csv q3-v1-100
```

Repeat with 200 users and then the other endpoint. Keep wait time, spawn rate, duration, host, and payload unchanged. To save the required screenshots, run Locust with its web UI (omit `--headless`), configure the same user count and spawn rate, start the run, then capture the Statistics and Charts tabs.

Q4: use `STATUS_PATH=/status` or `/stream`, and run at 50, 100, then 200 users with the same wait time and spawn rate for both endpoints. For example:

```powershell
$env:STATUS_PATH='/status'
python -m locust -f locustfile.py --host http://127.0.0.1:8000 --users 50 --spawn-rate 10 --run-time 30s --headless --csv q4-poll-50
```

The current Locust task uses streaming mode but records the HTTP setup response and does not consume the full SSE stream. Treat its measurements as request setup latency, not client-observed staleness. Add event consumption and client timestamps for a final 3-second staleness decision. The code is a teaching spike, not production booking or order management.

## AI transcript and experiment evidence

The written solution includes prompts and clearly labeled draft responses. Locust CSV exports are included in the Q3/Q4 folders. No web UI screenshots or exported AI conversation are included. Follow `SUBMISSION_GUIDE.md` to capture Locust screens, attach actual AI transcript evidence, and publish the code repository link.
