# Employee Performance Evaluation

# An organization stores quarterly performance scores for its employees. Each record includes an employee ID, employee name, and a tuple of scores.

# employees = [ ("E001", "Ravi", (80, 75, 90)), ("E002", "Anita", (60, 65, 70)), ("E003", "Kiran", (88, 92, 85)), ("E004", "Sita", (72, 70, 68)) ]

# 2. Calculate the average score for each employee.

# 3. Based on the average score, classify employees using control flow:

# a. "Excellent" → average ≥ 85

# b. "Good" → 70 ≤ average < 85

# c. "Needs Improvement" → average < 70

# 4. Using a list comprehension, create a list of employees who do not fall under "Needs Improvement".

# 5. Identify the employee with the highest average score.

# 6. Display:

# a. The total number of employees in each performance category

# b. The name of the top-performing employee


employees = [
    ("E001", "Ravi", (80, 75, 90)),
    ("E002", "Anita", (60, 65, 70)),
    ("E003", "Kiran", (88, 92, 85)),
    ("E004", "Sita", (72, 70, 68))
]

# 1. Convert the given data into a dictionary:
# a. Key → Employee ID
# b. Value → A tuple containing employee name and their scores
employee_dict={
    emp_id:(name,scores) for emp_id,name,scores in employees
}

# 2. Calculate the average score for each employee.
# 3. Based on the average score, classify employees using control flow:
# a. "Excellent" → average ≥ 85
# b. "Good" → 70 ≤ average < 85
# c. "Needs Improvement" → average < 70
performance={}
for emp_id, (name, scores) in employee_dict.items():
    average = sum(scores) / len(scores)
    if average >= 85:
        category = "Excellent"
    elif average >= 70:
        category = "Good"
    else:
        category = "Needs Improvement"
    performance[emp_id] = {
        "name": name,
        "average": average,
        "category": category
    }

# 4. Using a list comprehension, create a list of employees who do not fall under "Needs Improvement".
good_employees = [
    details["name"]
    for details in performance.values()
    if details["category"] != "Needs Improvement"
]

# 5. Identify the employee with the highest average score.
top_employee_name = ""
highest_avg = 0

for emp_id, (name, scores) in employee_dict.items():
    avg = sum(scores) / len(scores)
    if avg > highest_avg:
        highest_avg = avg
        top_employee_name = name

# 6. Display:
# a. The total number of employees in each performance category
# b. The name of the top-performing employee
category_count = {
    "Excellent": 0,
    "Good": 0,
    "Needs Improvement": 0
}
for details in performance.values():
    category_count[details["category"]] += 1

# 6b. Display results
print("Performance Category Counts:")
for category, count in category_count.items():
    print(f"{category}: {count}")

print("\nTop Performing Employee:")
print(top_employee_name)
