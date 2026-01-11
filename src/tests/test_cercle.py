import pytest
from ducTestTools import area_circle, area_circle_part

@pytest.mark.parametrize("rayon, res", [
    (1, 3.141592653),
    (3.57, 40.03928421),
    (11.719, 431.4505045),
])

def test_area_circle_ok(rayon,res):
    assert area_circle(rayon=rayon) == pytest.approx(res, rel=1e-3)

def test_area_circle_invalid_zero():
    with pytest.raises(ValueError):
        area_circle(rayon=0)

def test_area_circle_invalid_negative():
    with pytest.raises(ValueError):
        area_circle(rayon=-1)

def test_area_circle_missing_var():
    with pytest.raises(TypeError):
        area_circle()

def test_area_circle_wrong_var():
    with  pytest.raises(TypeError):
        area_circle(rayon="test")


@pytest.mark.parametrize("rayon2, angle, res2", [
    (3.57, 45, 5.00491052),
    (1, 360, 3.1415926),
    (11.719, 10, 11.9847362),
])

def test_area_circle_part_ok(rayon2, angle, res2):
    assert area_circle_part(rayon=rayon2, angle=angle) == pytest.approx(res2, rel=1e-3)

def test_area_circle_part_invalid_zero():
    with pytest.raises(ValueError):
        area_circle_part(rayon=0, angle=10)

def test_area_circle_part_invalid_negative():
    with pytest.raises(ValueError):
        area_circle_part(rayon=-1, angle=45)

def test_area_circle_part_missing_var():
    with pytest.raises(TypeError):
        area_circle_part(angle=360)

def test_area_circle_part_wrong_var():
    with  pytest.raises(TypeError):
        area_circle_part(rayon="test", angle=45)

