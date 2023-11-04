"""Tests unitaires des primitives geometriques."""
from edp_counter.geometry import has_crossed, side_of_line


def test_side_sign_is_opposite_on_each_side():
    a, b = (5, 0), (5, 10)          # ligne verticale x = 5
    assert side_of_line(a, b, (1, 5)) > 0   # a gauche
    assert side_of_line(a, b, (9, 5)) < 0   # a droite


def test_point_on_line_is_zero():
    assert side_of_line((0, 0), (0, 10), (0, 5)) == 0


def test_crossing_detected_both_directions():
    a, b = (5, 0), (5, 10)
    assert has_crossed(a, b, (1, 5), (9, 5)) != 0   # gauche -> droite
    assert has_crossed(a, b, (9, 5), (1, 5)) != 0   # droite -> gauche
    # les deux sens doivent avoir des signes opposes
    assert has_crossed(a, b, (1, 5), (9, 5)) == -has_crossed(a, b, (9, 5), (1, 5))


def test_no_crossing_when_same_side():
    a, b = (5, 0), (5, 10)
    assert has_crossed(a, b, (1, 5), (2, 5)) == 0


def test_centered_line_vertical():
    from edp_counter.geometry import centered_line
    assert centered_line("vertical", 640, 480) == ((320, 0), (320, 480))


def test_centered_line_horizontal():
    from edp_counter.geometry import centered_line
    assert centered_line("horizontal", 640, 480) == ((0, 240), (640, 240))
