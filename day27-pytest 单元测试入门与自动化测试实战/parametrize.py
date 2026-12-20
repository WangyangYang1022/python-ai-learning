from pytest import raises

from application_utils import get_status_name,calculate_fee

import pytest


@pytest.mark.parametrize(
    'para,result',
    [(5, '不予受理'), (6, '准予批准'), (7, '补正'),(99,'未知状态')]
)
def test_get_status_name(para,result):
    assert get_status_name(para)==result


@pytest.mark.parametrize(
    "amount, rate, expected",
    [
        (1000, 0.1, 100),
        (2000, 0.1, 200),
        (5000, 0.2, 1000),
        (0, 0.1, 0),
        (1000, 0, 0),
        (-100,0,ValueError)
    ],
)
def test_calculate_fee(amount, rate, expected):
    with pytest.raises(ValueError,match='金额不能小于0'):
        calculate_fee(-100,0)