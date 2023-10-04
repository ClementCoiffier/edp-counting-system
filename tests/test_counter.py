"""Tests unitaires de la logique de comptage."""
from edp_counter.counter import LineCounter


def test_first_observation_does_not_count():
    counter = LineCounter((5, 0), (5, 10))
    assert counter.update(1, (1, 5)) == 0
    assert counter.total == 0


def test_object_counted_once_when_crossing():
    counter = LineCounter((5, 0), (5, 10))
    counter.update(1, (1, 5))         # premiere position
    counter.update(1, (9, 5))         # franchit la ligne
    assert counter.total == 1


def test_same_track_not_counted_twice():
    counter = LineCounter((5, 0), (5, 10))
    counter.update(1, (1, 5))
    counter.update(1, (9, 5))         # franchit
    counter.update(1, (1, 5))         # revient : ne recompte pas
    assert counter.total == 1


def test_multiple_tracks_counted_independently():
    counter = LineCounter((5, 0), (5, 10))
    for track_id in (1, 2, 3):
        counter.update(track_id, (1, 5))
        counter.update(track_id, (9, 5))
    assert counter.total == 3


def test_reset_clears_state():
    counter = LineCounter((5, 0), (5, 10))
    counter.update(1, (1, 5))
    counter.update(1, (9, 5))
    counter.reset()
    assert counter.total == 0
