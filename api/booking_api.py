from playwright.sync_api import APIRequestContext, APIResponse


class BookingApi:
    def __init__(self, request: APIRequestContext):
        self.request = request

    def create_token(self, username: str, password: str) -> APIResponse:
        return self.request.post(
            "/auth", data={"username": username, "password": password}
        )

    def get_booking_ids(self) -> APIResponse:
        return self.request.get("/booking")

    def get_booking(self, booking_id: int) -> APIResponse:
        return self.request.get(f"/booking/{booking_id}")

    def create_booking(self, booking: dict) -> APIResponse:
        return self.request.post("/booking", data=booking)

    def update_booking(
        self, booking_id: int, booking: dict, token: str | None = None
    ) -> APIResponse:
        return self.request.put(
            f"/booking/{booking_id}", data=booking, headers=self._auth(token)
        )

    def delete_booking(self, booking_id: int, token: str | None = None) -> APIResponse:
        return self.request.delete(f"/booking/{booking_id}", headers=self._auth(token))

    @staticmethod
    def _auth(token: str | None) -> dict:
        return {"Cookie": f"token={token}"} if token else {}