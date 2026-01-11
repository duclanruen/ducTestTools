import pytest
from ducTestTools import area_triangle

@pytest.mark.parametrize("a, b, c, res", [
    (10, 20, 22.36, 100.0),
    (118.6784, 104.4931, 121.1218, 5636.81),
    (30.5951, 86.8191, 60.6712, 573.0),
])

def test_area_triangle_ok(a,b,c,res):
    assert area_triangle(cote_a=a,cote_b=b,cote_c=c) == pytest.approx(res, rel=1e-3)

def test_area_triangle_invalid_zero():
    with pytest.raises(ValueError):
        area_triangle(cote_a=0, cote_b=2, cote_c=5)

def test_area_triangle_invalid_negative():
    with pytest.raises(ValueError):
        area_triangle(cote_a=-4, cote_b=7, cote_c=4)

def test_area_triangle_missing_var():
    with pytest.raises(TypeError):
        area_triangle()

def test_area_triangle_wrong_var():
    with pytest.raises(TypeError):
        area_triangle(cote_a=10., cote_b=7.0, cote_c="24")

