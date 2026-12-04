
import pytest

from rental import Rental
from vehicle import LuxuryCar


@pytest.fixture
def rental():
    vehicle = LuxuryCar(
        "KDL 789C",
        "Mercedes-Benz",
        "E-Class",
        2024,
        15000
    )

    return Rental("R001", None, vehicle, 5)


@pytest.mark.parametrize("actual_days", [0, -1, -5])
def test_rejects_invalid_actual_days(rental, actual_days):
    with pytest.raises(ValueError):
        rental.complete_rental(actual_days)

    assert rental.status == "ACTIVE"


def test_rejects_negative_damage_charge(rental):
    with pytest.raises(ValueError):
        rental.complete_rental(5, damage_charge=-500)

    assert rental.status == "ACTIVE"


def test_successful_rental_return(rental):
    rental.complete_rental(actual_days=6)

    assert rental.status == "COMPLETED"
    assert rental.actual_days == 6
    assert rental.late_fee == 3000
    assert rental.calculate_total() == 85500
