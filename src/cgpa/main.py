from cgpa.reader import calculate_cgpa

result = calculate_cgpa("data/sample_grades.xlsx")
print(f"CGPA: {result:.2f}")
