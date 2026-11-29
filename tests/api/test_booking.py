import pytest
from utils.data_generator import build_booking_payload


@pytest.mark.smoke
@pytest.mark.api
def test_create_booking_returns_id_and_data(booking_client):
    payload = build_booking_payload()
    response = booking_client.create_booking(payload)

    assert response.status == 200
    body = response.json()
    assert body["bookingid"] > 0
    assert body["booking"]["firstname"] == payload["firstname"]
    assert body["booking"]["totalprice"] == payload["totalprice"]

    booking_client.delete_booking(body["bookingid"])  # cleanup


@pytest.mark.regression
@pytest.mark.api
def test_get_booking_returns_created_data(booking_client, created_booking):
    response = booking_client.get_booking(created_booking["id"])

    assert response.status == 200
    body = response.json()
    assert body["firstname"] == created_booking["payload"]["firstname"]
    assert body["lastname"] == created_booking["payload"]["lastname"]
    assert body["bookingdates"] == created_booking["payload"]["bookingdates"]


@pytest.mark.regression
@pytest.mark.api
def test_update_booking(booking_client, created_booking):
    new_payload = build_booking_payload(firstname="Updated", totalprice=999)
    response = booking_client.update_booking(created_booking["id"], new_payload)

    assert response.status == 200
    assert response.json()["firstname"] == "Updated"
    assert response.json()["totalprice"] == 999


@pytest.mark.regression
@pytest.mark.api
def test_delete_booking(booking_client, created_booking):
    response = booking_client.delete_booking(created_booking["id"])
    assert response.status == 201  # this service returns 201 on delete

    assert booking_client.get_booking(created_booking["id"]).status == 404


@pytest.mark.regression
@pytest.mark.api
def test_get_nonexistent_booking_returns_404(booking_client):
    assert booking_client.get_booking(999999999).status == 404


@pytest.mark.regression
@pytest.mark.api
def test_update_without_token_is_forbidden(booking_client, created_booking):
    # call the API directly with no token, on purpose
    response = booking_client.request.put(
        f"/booking/{created_booking['id']}", data=build_booking_payload()
    )
    assert response.status == 403