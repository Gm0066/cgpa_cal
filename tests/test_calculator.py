import pytest
from cgpa.calculator import grade_to_point
from cgpa.reader import calculate_cgpa

def test_grade_to_point_valid_grades():
    assert grade_to_point("A") == 11
    assert grade_to_point("A+") == 12
    assert grade_to_point("F") == 0
    assert grade_to_point("B+") == 9
    assert grade_to_point("C-") == 4


# SAT isn't a real grade, so it should return None
def test_grade_to_point_invalid_grade():
    assert grade_to_point("SAT") is None


def test_calculate_cgpa_sample():
    result = calculate_cgpa("data/sample_grades.xlsx")
    assert result == pytest.approx(8.71, abs=0.01)