import pytest

from errors import ValidationError
from rules import ensure_weight_fits


def test_empty_weights_allow_new_weight():
    ensure_weight_fits([], 50)


def test_weight_over_100_raises_validation_error():
    with pytest.raises(ValidationError, match="100"):
        ensure_weight_fits([60], 50)


def test_weight_exactly_100_is_allowed():
    ensure_weight_fits([60], 40)


def test_decimal_weights_total_100_is_allowed():
    ensure_weight_fits([9.3, 27.3, 33.7], 29.7)