import random
from datetime import date, timedelta


def build_booking_payload(**overrides) -> dict:
    checkin = date.today() + timedelta(days=random.randint(1, 30))
    payload = {
        "firstname": f"Test{random.randint(1000, 9999)}",
        "lastname": "Automation",
        "totalprice": random.randint(100, 1000),
        "depositpaid": True,
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": (checkin + timedelta(days=3)).isoformat(),
        },
        "additionalneeds": "Breakfast",
    }
    payload.update(overrides)
    return payload