import pytest

from api.booking_api import BookingApi
from data.api_data import ADMIN, build_booking


@pytest.mark.smoke
def test_token_dla_poprawnych_danych(booking_api: BookingApi):
    response = booking_api.create_token(**ADMIN)

    assert response.status == 200
    assert response.json()["token"]


@pytest.mark.regression
def test_token_dla_blednych_danych(booking_api: BookingApi):
    response = booking_api.create_token("admin", "zle_haslo")

    assert "token" not in response.json()
    assert response.json()["reason"] == "Bad credentials"


@pytest.mark.smoke
def test_lista_rezerwacji(booking_api: BookingApi):
    response = booking_api.get_booking_ids()

    assert response.status == 200
    lista = response.json()
    assert len(lista) > 0
    assert "bookingid" in lista[0]


@pytest.mark.smoke
def test_utworzenie_rezerwacji(booking_api: BookingApi, token: str):
    wysylane = build_booking(firstname="Anna", lastname="Nowak")

    response = booking_api.create_booking(wysylane)

    assert response.status == 200
    dane = response.json()
    assert dane["bookingid"]
    assert dane["booking"]["firstname"] == "Anna"
    assert dane["booking"]["lastname"] == "Nowak"
    booking_api.delete_booking(dane["bookingid"], token)


@pytest.mark.regression
def test_odczyt_rezerwacji(booking_api: BookingApi, created_booking: dict):
    response = booking_api.get_booking(created_booking["bookingid"])

    assert response.status == 200
    assert response.json()["firstname"] == "Jan"
    assert response.json()["lastname"] == "Kowalski"


@pytest.mark.regression
def test_aktualizacja_rezerwacji(
    booking_api: BookingApi, created_booking: dict, token: str
):
    nowe = build_booking(firstname="Piotr", totalprice=500)

    response = booking_api.update_booking(created_booking["bookingid"], nowe, token)

    assert response.status == 200
    assert response.json()["firstname"] == "Piotr"
    assert response.json()["totalprice"] == 500


@pytest.mark.regression
def test_usuniecie_rezerwacji(
    booking_api: BookingApi, created_booking: dict, token: str
):
    booking_id = created_booking["bookingid"]

    response = booking_api.delete_booking(booking_id, token)

    assert response.status == 201
    assert booking_api.get_booking(booking_id).status == 404


@pytest.mark.regression
def test_aktualizacja_bez_tokena(booking_api: BookingApi, created_booking: dict):
    response = booking_api.update_booking(
        created_booking["bookingid"], build_booking(firstname="Haker")
    )

    assert response.status == 403


@pytest.mark.regression
def test_usuniecie_bez_tokena(booking_api: BookingApi, created_booking: dict):
    response = booking_api.delete_booking(created_booking["bookingid"])

    assert response.status == 403


@pytest.mark.regression
def test_odczyt_nieistniejacej_rezerwacji(booking_api: BookingApi):
    response = booking_api.get_booking(999999999)

    assert response.status == 404