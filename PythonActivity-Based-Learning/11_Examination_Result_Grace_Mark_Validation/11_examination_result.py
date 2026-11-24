# ============================================================
# Case Study 11: Examination Result and Grace-Mark Validation
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, nested lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 11: EXAMINATION RESULT & GRACE-MARK VALIDATION")
print("=" * 65)

# ---- Fixed policy (assumptions) ----
PASS_PERCENT = 40          # subject pass = 40% of max marks
GRACE_LIMIT = 5            # max grace marks per subject
TOTAL_GRACE_LIMIT = 10     # max total grace per student
DISTINCTION = 75
FIRST_CLASS = 60
SECOND_CLASS = 50

# ---- Student data: nested list ----
# Each student: [name, [ (subject, max_marks, marks_obtained), ... ] ]
students = [
    ["Aarav Sharma", [("Mathematics", 100, 38), ("Physics", 100, 72), ("Chemistry", 100, 65), ("English", 100, 81), ("Computer Science", 100, 90)]],
    ["Priya Patel", [("Mathematics", 100, 35), ("Physics", 100, 36), ("Chemistry", 100, 70), ("English", 100, 55), ("Computer Science", 100, 62)]],
    ["Rohan Reddy", [("Mathematics", 100, 85), ("Physics", 100, 88), ("Chemistry", 100, 79), ("English", 100, 92), ("Computer Science", 100, 95)]],
    ["Sneha Iyer", [("Mathematics", 100, 30), ("Physics", 100, 28), ("Chemistry", 100, 45), ("English", 100, 52), ("Computer Science", 100, 41)]],
    ["Vikram Singh", [("Mathematics", 100, 40), ("Physics", 100, 39), ("Chemistry", 100, 60), ("English", 100, 48), ("Computer Science", 100, 70)]],
]

# Pattern generation: decorative line using a loop
for i in range(65):
    print("*", end="")
print()

# ---- Process each student ----
for student in students:
    name, subjects = student          # unpacking
    print("\nStudent: " + name)
    print("-" * 65)

    total_max = 0
    total_obtained = 0
    total_grace_used = 0
    failed_subjects = 0
    grace_subjects = []

    # Process each subject (tuple unpacking)
    for subject, max_marks, marks in subjects:
        pass_marks = max_marks * PASS_PERCENT // 100
        final_marks = marks
        grace_given = 0

        # Grace-mark policy: only if failed but within GRACE_LIMIT of pass
        if marks < pass_marks:
            shortfall = pass_marks - marks
            if shortfall <= GRACE_LIMIT and total_grace_used + shortfall <= TOTAL_GRACE_LIMIT:
                grace_given = shortfall
                final_marks = marks + grace_given
                total_grace_used = total_grace_used + grace_given
                grace_subjects.append(subject)
            else:
                failed_subjects = failed_subjects + 1

        # Safety: never exceed maximum marks
        if final_marks > max_marks:
            final_marks = max_marks

        total_max = total_max + max_marks
        total_obtained = total_obtained + final_marks

        status = "PASS"
        if final_marks < pass_marks:
            status = "FAIL"
        print(subject + ": " + str(marks) + "/" + str(max_marks) +
              "  Grace: +" + str(grace_given) + "  Final: " + str(final_marks) + "  [" + status + "]")

    percentage = total_obtained * 100 // total_max

    # Final classification (nested conditionals)
    if failed_subjects > 0:
        result = "FAIL"
    elif percentage >= DISTINCTION:
        result = "PASS - Distinction"
    elif percentage >= FIRST_CLASS:
        result = "PASS - First Class"
    elif percentage >= SECOND_CLASS:
        result = "PASS - Second Class"
    else:
        result = "PASS"

    print("-" * 65)
    print("Total: " + str(total_obtained) + "/" + str(total_max) + "  (" + str(percentage) + "%)")
    print("Grace used: " + str(total_grace_used) + " marks in " + str(len(grace_subjects)) + " subject(s)")
    if len(grace_subjects) > 0:
        print("Grace subjects: " + ", ".join(grace_subjects))
    print("Result: " + result)

print("\n" + "=" * 65)
print("  END OF CASE STUDY 11")
print("=" * 65)
