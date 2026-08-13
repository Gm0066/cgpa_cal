import openpyxl
from cgpa.calculator import grade_to_point

def calculate_cgpa(filepath): 
    # Load the workbook and select the active worksheet
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active

    total_quality_points = 0
    total_credits = 0

    # Iterate through the rows and process each course (skip header row, skip SAT)
    for course, grade, credits in ws.iter_rows(min_row=2, values_only=True):
        clean_grade = grade.strip()
        point = grade_to_point(clean_grade)
        
        if point is None:
            continue

        credit_value = float(credits)
        total_quality_points += point * credit_value
        total_credits += credit_value


    cgpa = total_quality_points / total_credits
    return cgpa