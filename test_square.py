from square import get_square

def test_positive():
    x=5
    expected=25
    result=get_square(x)
    assert result==expected

def test_one():
    x=1
    expected=1
    result=get_square(x)
    assert result==expected

def test_negative():
    x=-3
    expected=9
    result=get_square(x)
    assert result==expected