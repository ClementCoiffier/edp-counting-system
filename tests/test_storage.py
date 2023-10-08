"""Tests unitaires du stockage horodate des comptages."""
import csv
import datetime as dt

from edp_counter.storage import CountStorage


def test_events_are_logged(tmp_path):
    storage = CountStorage(str(tmp_path), sampling_minutes=60)
    storage.log_event(track_id=1, class_id=1, direction=1)
    with open(storage.events_path, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["timestamp", "track_id", "class_id", "direction"]
    assert len(rows) == 2  # entete + 1 evenement


def test_summary_flushes_after_sampling_window(tmp_path):
    storage = CountStorage(str(tmp_path), sampling_minutes=60)
    base = dt.datetime(2023, 10, 1, 8, 0, 0)
    storage.log_event(1, 1, 1, when=base)
    storage.log_event(2, 1, 1, when=base + dt.timedelta(minutes=90))  # au-dela de la fenetre
    with open(storage.summary_path, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert len(rows) >= 2  # entete + au moins une fenetre agregee
