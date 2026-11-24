# ============================================================
# Case Study 20: University Admission Decision Engine
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, nested lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 20: UNIVERSITY ADMISSION DECISION ENGINE")
print("=" * 65)

# Course thresholds: list of tuples (course, min_aggregate, min_each_subject, seats)
courses = [
    ("B.Tech CSE", 180, 60, 3),
    ("B.Tech ECE", 160, 50, 2),
]

# Candidates: list of tuples (name, maths, physics, chemistry, entrance_score)
candidates = [
    ("Aarav Sharma", 85, 80, 78, 92),
    ("Priya Patel", 62, 58, 60, 75),
    ("Rohan Reddy", 90, 88, 85, 95),
    ("Sneha Iyer", 45, 48, 42, 60),
    ("Vikram Singh", 70, 65, 68, 80),
    ("Ananya Rao", 85, 80, 78, 88),   # tie with Aarav on aggregate, lower entrance
    ("Karan Mehta", 55, 52, 58, 70),
    ("Divya Nair", 95, 92, 90, 98),
]

# Pattern generation
for i in range(65):
    print("*", end="")
print()

# ---- Evaluate eligibility for B.Tech CSE (first course) ----
course_name, min_agg, min_each, seats = courses[0]   # unpacking
print("Course: " + course_name)
print("Min aggregate: " + str(min_agg) + "/300   Min each subject: " + str(min_each) + "   Seats: " + str(seats))
print("-" * 65)

eligible = []   # list of tuples (name, aggregate, entrance, maths)

for name, maths, physics, chemistry, entrance in candidates:   # unpacking
    aggregate = maths + physics + chemistry
    # Subject eligibility: each subject >= min_each
    subject_ok = True
    if maths < min_each or physics < min_each or chemistry < min_each:
        subject_ok = False

    agg_ok = aggregate >= min_agg

    if subject_ok and agg_ok:
        eligible.append((name, aggregate, entrance, maths))
        print(name + ": Agg " + str(aggregate) + "  Entrance " + str(entrance) + "  -> ELIGIBLE")
    else:
        reason = ""
        if not subject_ok:
            reason = "subject below minimum"
        if not agg_ok:
            if reason != "":
                reason = reason + ", "
            reason = reason + "aggregate below minimum"
        print(name + ": Agg " + str(aggregate) + "  Entrance " + str(entrance) + "  -> NOT ELIGIBLE (" + reason + ")")

print("\n" + "-" * 65)
print("RANKING ELIGIBLE CANDIDATES (Bubble Sort)")
print("Tie-breaking: 1) Aggregate  2) Entrance  3) Maths  4) Name (A-Z)")
print("-" * 65)

# Bubble sort: higher aggregate first; if tie, higher entrance; if tie, higher maths; if tie, name A-Z
# Manual sorting using loops (syllabus: loops + conditionals)
n = len(eligible)
i = 0
while i < n:
    j = 0
    while j < n - 1 - i:
        a = eligible[j]
        b = eligible[j + 1]
        swap = False
        # Compare a vs b: should b come before a?
        if b[1] > a[1]:
            swap = True
        elif b[1] == a[1] and b[2] > a[2]:
            swap = True
        elif b[1] == a[1] and b[2] == a[2] and b[3] > a[3]:
            swap = True
        elif b[1] == a[1] and b[2] == a[2] and b[3] == a[3] and b[0] < a[0]:
            swap = True

        if swap:
            # Swap using temporary variable (unpacking swap)
            temp = eligible[j]
            eligible[j] = eligible[j + 1]
            eligible[j + 1] = temp
        j = j + 1
    i = i + 1

# Print ranked list with selection
rank = 0
for name, aggregate, entrance, maths in eligible:   # unpacking
    rank = rank + 1
    if rank <= seats:
        decision = "SELECTED"
    else:
        decision = "WAITLIST"
    print("Rank " + str(rank) + ": " + name + "  Agg: " + str(aggregate) +
          "  Entrance: " + str(entrance) + "  Maths: " + str(maths) + "  [" + decision + "]")

print("\n" + "-" * 65)
print("Total eligible: " + str(len(eligible)) + " out of " + str(len(candidates)))
print("Seats available: " + str(seats))

# Also show ECE eligibility summary (without ranking, for comparison)
print("\n" + "-" * 65)
print("Quick check for B.Tech ECE (Min agg 160, Min each 50):")
print("-" * 65)
ece_course, ece_agg, ece_each, ece_seats = courses[1]
ece_eligible = 0
for name, maths, physics, chemistry, entrance in candidates:
    agg = maths + physics + chemistry
    if maths >= ece_each and physics >= ece_each and chemistry >= ece_each and agg >= ece_agg:
        ece_eligible = ece_eligible + 1
        print("  " + name + " -> ELIGIBLE (Agg " + str(agg) + ")")
print("ECE eligible count: " + str(ece_eligible))

print("\n" + "=" * 65)
print("  END OF CASE STUDY 20")
print("=" * 65)
