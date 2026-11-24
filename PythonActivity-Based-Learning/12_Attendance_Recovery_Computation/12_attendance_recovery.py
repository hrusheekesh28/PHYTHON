# ============================================================
# Case Study 12: Attendance Recovery Computation
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 12: ATTENDANCE RECOVERY COMPUTATION")
print("=" * 65)

ELIGIBILITY = 75   # % required to be eligible

# Student data: list of tuples (name, classes_held, classes_attended)
students = [
    ("Aarav Sharma", 120, 78),
    ("Priya Patel", 120, 95),
    ("Rohan Reddy", 120, 90),
    ("Sneha Iyer", 120, 60),
    ("Vikram Singh", 120, 84),
]

# Pattern generation
for i in range(65):
    print("*", end="")
print()

for name, held, attended in students:   # tuple unpacking
    print("\nStudent: " + name)
    print("-" * 65)
    print("Classes held: " + str(held) + "   Attended: " + str(attended))

    # Current percentage (integer arithmetic + float check)
    current_percent = attended * 100 // held
    print("Current attendance: " + str(current_percent) + "%")

    if current_percent >= ELIGIBILITY:
        print("Status: ELIGIBLE (already at or above " + str(ELIGIBILITY) + "%)")
        # How many classes can be missed and still stay eligible?
        # Find max missable by loop
        missable = 0
        temp_held = held
        temp_attended = attended
        while True:
            temp_held = temp_held + 1
            if temp_attended * 100 >= ELIGIBILITY * temp_held:
                missable = missable + 1
            else:
                break
            if missable > 50:
                break
        print("Can miss next " + str(missable) + " class(es) and still stay eligible.")
    else:
        print("Status: NOT ELIGIBLE (needs " + str(ELIGIBILITY) + "%)")
        shortfall_classes = 0
        # Minimum consecutive classes to attend (loop method)
        temp_held = held
        temp_attended = attended
        while temp_attended * 100 < ELIGIBILITY * temp_held:
            temp_held = temp_held + 1
            temp_attended = temp_attended + 1
            shortfall_classes = shortfall_classes + 1
            if shortfall_classes > 500:
                break
        print("Minimum consecutive classes to attend: " + str(shortfall_classes))
        print("After attending " + str(shortfall_classes) + " more: " +
              str(temp_attended) + "/" + str(temp_held) + " = " +
              str(temp_attended * 100 // temp_held) + "%")

    # Future scenarios: attend 100%, 80%, 50% of next 20 classes
    print("\nFuture scenarios (next 20 classes):")
    scenarios = [("Attend 100%", 20), ("Attend 80%", 16), ("Attend 50%", 10)]
    for label, will_attend in scenarios:   # unpacking
        new_held = held + 20
        new_attended = attended + will_attend
        new_percent = new_attended * 100 // new_held
        if new_percent >= ELIGIBILITY:
            verdict = "ELIGIBLE"
        else:
            verdict = "NOT ELIGIBLE"
        print("  " + label + " -> " + str(new_attended) + "/" + str(new_held) +
              " = " + str(new_percent) + "%  [" + verdict + "]")

print("\n" + "=" * 65)
print("  END OF CASE STUDY 12")
print("=" * 65)
