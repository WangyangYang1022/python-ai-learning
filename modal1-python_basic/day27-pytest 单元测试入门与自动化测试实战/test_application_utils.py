import pytest

from application_utils import get_status_name,validate_age


def test_get_status_name() -> str:
    name = get_status_name(6)
    assert name

def test_get_status5():
    assert get_status_name(5)=='不予受理'

def test_get_status6():
    assert get_status_name(6)=='准予批准'

def test_get_status7():
    assert get_status_name(7)=='补正'

def test_get_unknow_status():
    assert get_status_name(99)=='未知状态'

def validate_amount(amount:float):
    if amount<0:
        raise ValueError('金额不能小于零')
    return True

def test_validate_amount():
    with pytest.raises(ValueError,match='金额不能小于零'):
        validate_amount(-20)



def test_validate_age():
    with pytest.raises(ValueError,match='不能小于零'):
        validate_age(-20)