from locust import HttpUser, task, between

class StatusUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def observe_status(self):
        # Run separately with STATUS_PATH=/status or /stream.
        self.client.get(__import__("os").getenv("STATUS_PATH", "/status"), params={"order_id": "0"}, stream=True)
