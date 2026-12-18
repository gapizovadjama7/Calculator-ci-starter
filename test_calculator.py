import pytest
from calculator import Calculator

@pytest.fixture
def calc():
  return Calculator()


def test_add(calc):
  assert calc.add(2.0, 3.0) == 5.0
  assert calc.add(-1.0, 1.0) == 0.0

def test_subtract(calc):
  assert calc.subtract(5.0, 3.0) == 2.0
  assert calc.subtract(1.0, 5.0) == -4.0

def test_multiply(calc):
  assert calc.multiply(3.0, 3.0) == 9.0
  assert calc.multiply(-2.0, 4.0) == -8.0

def test_divide(calc):
  assert calc.divide(10.0, 2.0) == 5.0

def test_divide_by_zero(calc):
  with pytest.raises(ValueError):
    calc.divide(5.0, 0.0)

@pytest.mark.parametrize(
  "a, b, expected",
  [
    (7.5, 2.5, 3.0),
    (1.0, 3.0, 0.3333333333333333),
    (0.0, 5.0, 0.0),
  ],
)
def test_divide_parametrized(calc, a, b, expected):
  assert calc.divide(a,b) == pytest.approx(expetred)
  
@pytest.mark.parametrize(
  "a, b, expected",
  [
    (0.0, 0.0, 0.0),
    (-2.5, -3.5, 8.75),
    (1.5, 2.0, 3.0),
  ],
)
def test_multiply_parametrized(calc, a, b, expected):
  assert calc.multiply(a, b) == pytest.approx(expected)


