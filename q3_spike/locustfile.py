from locust import HttpUser, task, between

class BookingUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def create_booking(self):
        # Set ENDPOINT=/v1/bookings or /v2/bookings for separate runs.
        self.client.post(__import__("os").getenv("ENDPOINT", "/v1/bookings"), json={"seat": "A1"})
