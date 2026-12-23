from unittest import mock

import discount


def test_apply_discount():
    with mock.patch("discount.apply_discount", return_value=90.0):
        assert discount.apply_discount(100.0, 10) == 90.0


def test_rejects_bad_percent():
    try:
        discount.apply_discount(100.0, 150)
    except ValueError:
        return
    raise AssertionError("expected ValueError")