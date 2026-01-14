# assertions are fundamental to testing in Python.
def add(a, b):
    if a is None or b is None:
        raise ValueError("Both arguements must be provided")
    return a + b

def subtract(a,b):
     return a - b



def test_add():
    result = add(2, 3)
    assert result == 5


def test_subtract():
    result = subtract(5, 3)
    assert result == 2
