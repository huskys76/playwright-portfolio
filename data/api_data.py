API_BASE_URL = "https://restful-booker.herokuapp.com"

# publiczne dane demo z dokumentacji restful-booker, nie sekret
ADMIN = {"username": "admin", "password": "password123"}


def build_booking(**zmiany) -> dict:
    rezerwacja = {
        "firstname": "Jan",
        "lastname": "Kowalski",
        "totalprice": 200,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"},
        "additionalneeds": "Breakfast",
    }
    rezerwacja.update(zmiany)
    return rezerwacja