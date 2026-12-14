from codigo import *

def test_suma():
    assert suma(1, 2) == 3
    assert suma(0, 0) == 0
    assert suma(-1, 1) == 0
    assert suma(10, 20) == 30
    assert suma(-5, 5) == 0