import pytest

from fastapi_project.testing.add_function import add


def test_add():
    assert add(2, 3) == 5


# not efficient
def test_add_many_cases():
    assert add(2, 3) == 5
    assert add(0, 0) == 0
    assert add(100, 0) == 100
    assert add(1, 1) == 2


@pytest.mark.parametrize("a,b,result", [(2, 3, 5), (0, 0, 0), (100, 0, 100), (1, 1, 2)])
def test_add_parametrize(a, b, result):
    assert add(a, b) == result
