from playwright.sync_api import APIRequestContext, APIResponse
from utils.logger import get_logger
log = get_logger(__name__)


class BookingClient:
    def __init__(self, request: APIRequestContext):
        self.request = request
        self.token = None

    def authenticate(self, username: str, password: str) -> str:
        log.info("Authenticating API user: %s", username)
        response = self.request.post(
            "/auth", data={"username": username, "password": password}
        )
        assert response.ok, f"Auth failed: {response.status} {response.text()}"
        self.token = response.json()["token"]
        return self.token

    def _auth_headers(self) -> dict:
        return {"Cookie": f"token={self.token}"}

    def create_booking(self, payload: dict) -> APIResponse:
        log.info("Creating booking for: %s", payload["firstname"])
        response = self.request.post("/booking", data=payload)
        log.info("Create booking status: %s", response.status)
        return response

    def get_booking(self, booking_id: int) -> APIResponse:
        return self.request.get(f"/booking/{booking_id}")

    def update_booking(self, booking_id: int, payload: dict) -> APIResponse:
        return self.request.put(
            f"/booking/{booking_id}", data=payload, headers=self._auth_headers()
        )

    def delete_booking(self, booking_id: int) -> APIResponse:
        return self.request.delete(
            f"/booking/{booking_id}", headers=self._auth_headers()
        )