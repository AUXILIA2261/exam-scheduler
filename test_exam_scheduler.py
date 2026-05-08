import pytest
from exam_scheduler import assign_timeslot

def test_assigns_first_available_slot():
    slots = ["08:00", "10:00", "12:00"]
    result = assign_timeslot("Mathematics", slots)
    assert result == "08:00"

def test_assigns_slot_with_one_option():
    slots = ["14:00"]
    result = assign_timeslot("Accounting", slots)
    assert result == "14:00"

def test_no_slots_available_returns_none():
    result = assign_timeslot("Mathematics", [])
    assert result is None

def test_empty_course_name_raises_error():
    with pytest.raises(ValueError):
        assign_timeslot("", ["08:00", "10:00"])

def test_invalid_slots_type_raises_error():
    with pytest.raises(TypeError):
        assign_timeslot("Mathematics", "08:00")