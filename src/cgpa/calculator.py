GRADE_POINTS = {
    "A+": 12,
    "A": 11,
    "A-": 10,
    "B+": 9,
    "B": 8,
    "B-": 7,
    "C+": 6,
    "C": 5,
    "C-": 4,
    "D+": 3,
    "D": 2,
    "D-": 1,
    "F": 0
}

def grade_to_point(grade):

    if grade in GRADE_POINTS:
        return GRADE_POINTS[grade]
    else:
        return None

if __name__ == "__main__":
    print(grade_to_point("A"))
    print(grade_to_point("SAT"))