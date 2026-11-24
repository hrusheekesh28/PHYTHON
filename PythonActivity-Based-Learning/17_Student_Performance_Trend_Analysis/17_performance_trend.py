# ============================================================
# Case Study 17: Student Performance Trend Analysis
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, nested lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 17: STUDENT PERFORMANCE TREND ANALYSIS")
print("=" * 65)

# Nested list structure:
# [student_name, [ (subject, [exam1, exam2, exam3]), ... ] ]
students = [
    ["Aarav Sharma", [("Mathematics", [45, 62, 78]), ("Physics", [70, 72, 75]), ("Chemistry", [55, 60, 58])]],
    ["Priya Patel", [("Mathematics", [38, 35, 40]), ("Physics", [42, 45, 44]), ("Chemistry", [70, 75, 80])]],
    ["Rohan Reddy", [("Mathematics", [85, 88, 92]), ("Physics", [80, 82, 85]), ("Chemistry", [78, 80, 83])]],
    ["Sneha Iyer", [("Mathematics", [30, 32, 28]), ("Physics", [35, 33, 30]), ("Chemistry", [40, 38, 42])]],
]

WEAK_THRESHOLD = 40   # average below 40 = consistently weak
PASS_MARK = 40

# Pattern generation
for i in range(65):
    print("*", end="")
print()

for student in students:
    name, subjects = student   # unpacking nested list
    print("\nStudent: " + name)
    print("-" * 65)

    overall_total = 0
    overall_count = 0
    weak_subjects = []
    improving = 0
    declining = 0

    for subject, scores in subjects:   # unpacking tuple
        first = scores[0]
        last = scores[2]
        change = last - first

        # Average of 3 exams
        total = 0
        for s in scores:
            total = total + s
        average = total // 3

        overall_total = overall_total + total
        overall_count = overall_count + 3

        # Trend classification
        if change > 0:
            trend = "IMPROVING (+" + str(change) + ")"
            improving = improving + 1
        elif change < 0:
            trend = "DECLINING (" + str(change) + ")"
            declining = declining + 1
        else:
            trend = "STABLE (0)"

        # Consistently weak: average < threshold OR all scores < pass
        weak = False
        if average < WEAK_THRESHOLD:
            weak = True
        # Check all scores below pass
        all_below = True
        for s in scores:
            if s >= PASS_MARK:
                all_below = False
        if all_below:
            weak = True

        if weak:
            weak_subjects.append(subject)

        print(subject + ": " + str(scores) + "  Avg: " + str(average) +
              "  " + trend + ("  [WEAK]" if weak else ""))

    overall_average = overall_total // overall_count

    # Student classification
    if overall_average >= 75:
        classification = "Excellent"
    elif overall_average >= 60:
        classification = "Good"
    elif overall_average >= 40:
        classification = "Needs Improvement"
    else:
        classification = "At Risk - Intervention Required"

    print("-" * 65)
    print("Overall average: " + str(overall_average) + "%")
    print("Improving subjects: " + str(improving) + "   Declining: " + str(declining))
    if len(weak_subjects) > 0:
        print("Consistently weak subjects: " + ", ".join(weak_subjects))
    else:
        print("Consistently weak subjects: None")
    print("Classification: " + classification)

print("\n" + "=" * 65)
print("  END OF CASE STUDY 17")
print("=" * 65)
