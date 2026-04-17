import pytest
from datetime import date
from app.schemas.policy import PolicyInput
from app.domain.services.validators import validate_policy

def test_valid_input():
    policy = PolicyInput(
        dob=date(1995, 1, 1),
        gender="M",
        sum_assured=600000,
        modal_premium=20000,
        premium_frequency="Yearly",
        pt=15,
        ppt=10
    )

    assert validate_policy(policy) == True


def test_invalid_age():
    policy = PolicyInput(
        dob=date(2010, 1, 1),
        gender="M",
        sum_assured=600000,
        modal_premium=20000,
        premium_frequency="Yearly",
        pt=15,
        ppt=10
    )

    with pytest.raises(Exception):
        validate_policy(policy)