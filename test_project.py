from project import calculate_urgency, rank_subjects, is_valid

def test_calculate_urgency():
    assert calculate_urgency(10, 2, 20)==100.0
    assert calculate_urgency(5, 4, 10)==12.5


def test_rank_subjects():
    subjects=[
        {"name": "History", "urgency": 12.5},
        {"name": "Math", "urgency": 100.0},
        {"name": "Physics", "urgency": 40.0},
    ]
    ranked=rank_subjects(subjects)
    assert [s["name"] for s in ranked]==["Math", "Physics", "History"]

def test_is_valid():
    assert is_valid(5, 1, 10) is True
    assert is_valid(1, 1, 10) is True
    assert is_valid(10, 1, 10) is True
    assert is_valid(0, 1, 10) is False
    assert is_valid(11, 1, 10) is False
    assert is_valid(0.5, 0.1) is True
    assert is_valid(0, 0.1) is False
