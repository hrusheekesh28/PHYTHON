# Case Study 20: University Admission Decision Engine

**Python Activity-Based Learning Portfolio**  
Department of Computer Science  
Programming Syllabus: Computational Thinking, Algorithms, Flowcharts, Pseudocode, Variables, Data Types, Operators, Conditional Statements, Loops, Strings, Pattern Generation, Lists, Nested Lists, Tuples, Tuple Operations and Unpacking

---

## Table of Contents

1. Problem Statement
2. Objectives
3. Assumptions
4. Algorithm
5. Flowchart
6. Pseudocode
7. Python Source Code
8. Test Cases
9. Output Screenshots
10. Conclusion

---

## 1. Problem Statement

A university admits students to two engineering courses. Each course has its own minimum aggregate, its own minimum mark in every individual subject, and a fixed number of seats. When several candidates have the same aggregate, the entrance score decides the rank, and further ties are broken by the Mathematics mark and finally by the candidate name.

The problem is to write a Python program that tests every candidate against the subject and aggregate conditions of a course, builds a list of eligible candidates, ranks them according to the stated tie-breaking order, and marks each ranked candidate as SELECTED up to the number of seats and WAITLIST beyond that. The program must also report the reason for every rejection and show that the same logic produces a different result when the thresholds of the second course are used.

## 2. Objectives

The main objective is to design a Python program that processes candidate marks and course thresholds to produce a ranked admission list using only the topics covered in the assigned syllabus. The specific objectives are:

1. Test every candidate against subject-wise minimum marks and a course-specific aggregate threshold.
2. Build a list of eligible candidates and record the values needed for ranking.
3. Rank eligible candidates with a defined tie-breaking order.
4. Select candidates up to the number of available seats and waitlist the remainder.

**Syllabus topics exercised:** lists of tuples, tuple unpacking, compound conditions, bubble sort with nested while loops, multi-key comparison.

## 3. Assumptions

- Marks in Mathematics, Physics and Chemistry are out of 100 each, so the aggregate is out of 300.
- Two courses are defined: B.Tech CSE with a minimum aggregate of 180, a minimum of 60 in each subject and 3 seats, and B.Tech ECE with a minimum aggregate of 160, a minimum of 50 in each subject and 2 seats.
- A candidate is eligible for a course only if every subject condition and the aggregate condition are satisfied.
- Ranking uses the tie-breaking order: higher aggregate, then higher entrance score, then higher Mathematics mark, then name in alphabetical order.
- Only eligible candidates are ranked; ineligible candidates never occupy a seat or a waitlist position.
- Seats are filled strictly in rank order and everyone beyond the number of seats is waitlisted.
- The entrance score is out of 100 and is used only for ranking, not for eligibility.
- Counselling rounds, category quotas and document verification are outside the model.

## 4. Algorithm

1. START.
2. Store the course data as a list of tuples: (course, min_aggregate, min_each_subject, seats).
3. Store the candidate data as a list of tuples: (name, maths, physics, chemistry, entrance).
4. Take the first course and unpack its name, minimum aggregate, minimum per subject and seats.
5. Create an empty eligible list.
6. Repeat for each candidate tuple:
    - Unpack name, maths, physics and chemistry and entrance.
    - Compute aggregate = maths + physics + chemistry.
    - Set subject_ok = True and set it to False if any of the three marks is below the minimum per subject.
    - Set agg_ok = (aggregate >= min_aggregate).
    - If subject_ok and agg_ok then append (name, aggregate, entrance, maths) to the eligible list and display ELIGIBLE.
    - Else build the reason from the failed conditions and display NOT ELIGIBLE with the reason.
7. End of candidate loop.
8. Sort the eligible list using bubble sort with nested while loops and the comparison order aggregate, entrance, maths, name.
9. Repeat over the sorted list and assign a rank; the candidate is SELECTED if the rank is at most the number of seats and WAITLIST otherwise.
10. Display the total number of eligible candidates and the number of seats.
11. Repeat the eligibility test for the second course and display a count of eligible candidates for comparison.
12. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 20](flowchart.png)

*Figure 20.1: Flowchart for University Admission Decision Engine*

### Flowchart Symbols Used

| Symbol | Meaning | Used For |
|---|---|---|
| Rounded rectangle | Terminator | START and STOP |
| Rectangle | Process | Assignment, computation and display steps |
| Diamond | Decision | Every condition tested in the program |
| Arrow | Flow line | Order of execution, with red arrows marking loops |

## 6. Pseudocode

```
BEGIN
    courses <- [('B.Tech CSE', 180, 60, 3), ('B.Tech ECE', 160, 50, 2)]
    candidates <- [(name, maths, physics, chemistry, entrance), ...]
    course_name, min_agg, min_each, seats <- courses[0]
    eligible <- []

    FOR EACH (name, maths, physics, chemistry, entrance) IN candidates DO
        aggregate <- maths + physics + chemistry
        subject_ok <- TRUE
        IF maths < min_each OR physics < min_each OR chemistry < min_each THEN
            subject_ok <- FALSE
        END IF
        agg_ok <- aggregate >= min_agg

        IF subject_ok = TRUE AND agg_ok = TRUE THEN
            APPEND (name, aggregate, entrance, maths) TO eligible
            DISPLAY name, 'ELIGIBLE'
        ELSE
            reason <- ''
            IF subject_ok = FALSE THEN reason <- 'subject below minimum'
            IF agg_ok = FALSE THEN reason <- reason + 'aggregate below minimum'
            DISPLAY name, 'NOT ELIGIBLE', reason
        END IF
    END FOR

    n <- LENGTH(eligible)
    i <- 0
    WHILE i < n DO
        j <- 0
        WHILE j < n - 1 - i DO
            a <- eligible[j]
            b <- eligible[j + 1]
            swap <- FALSE
            IF b.aggregate > a.aggregate THEN swap <- TRUE
            ELSE IF b.aggregate = a.aggregate AND b.entrance > a.entrance THEN swap <- TRUE
            ELSE IF b.aggregate = a.aggregate AND b.entrance = a.entrance
                    AND b.maths > a.maths THEN swap <- TRUE
            ELSE IF all equal AND b.name < a.name THEN swap <- TRUE
            END IF
            IF swap = TRUE THEN exchange eligible[j] and eligible[j + 1]
            j <- j + 1
        END WHILE
        i <- i + 1
    END WHILE

    rank <- 0
    FOR EACH (name, aggregate, entrance, maths) IN eligible DO
        rank <- rank + 1
        IF rank <= seats THEN decision <- 'SELECTED' ELSE decision <- 'WAITLIST'
        DISPLAY rank, name, aggregate, entrance, maths, decision
    END FOR

    DISPLAY 'Total eligible', LENGTH(eligible), 'Seats', seats
    DISPLAY 'ECE eligibility check'
    FOR EACH candidate DO test against courses[1] and count
END
```

## 7. Python Source Code

File: [`20_admission_engine.py`](20_admission_engine.py)

```python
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
```

## 8. Test Cases

Eight candidates were evaluated for B.Tech CSE with three seats. The data includes a candidate below the subject minimum, a candidate exactly on the aggregate threshold, two candidates tied on aggregate, and a clearly top-ranked candidate.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Divya Nair | 95, 92, 90 (aggregate 277), entrance 98 | All subjects above 60, aggregate above 180 | Eligible, rank 1 | Selected | The strongest candidate on every tie-breaking criterion. |
| 2 | Rohan Reddy | 90, 88, 85 (aggregate 263), entrance 95 | Eligible | Rank 2 | Selected | Straightforward second rank; no tie to resolve. |
| 3 | Aarav Sharma | 85, 80, 78 (aggregate 243), entrance 92 | Eligible | Rank 3 | Selected | Ties with Ananya Rao on aggregate but wins on the entrance score, which is exactly the second tie-breaking rule. |
| 4 | Ananya Rao | 85, 80, 78 (aggregate 243), entrance 88 | Eligible | Rank 4 | Waitlist | Same aggregate and same Mathematics mark as Aarav but a lower entrance score, so the tie is broken correctly. |
| 5 | Priya Patel | 62, 58, 60 (aggregate 180), entrance 75 | Aggregate exactly 180 but Physics 58 < 60 | Not eligible: subject below minimum | Rejected | Proves that meeting the aggregate alone is not sufficient; the subject condition must also hold. |
| 6 | Karan Mehta | 55, 52, 58 (aggregate 165), entrance 70 | Both conditions fail | Not eligible: subject below minimum, aggregate below minimum | Rejected | The combined reason string reports both failures in one line. |
| 7 | Sneha Iyer | 45, 48, 42 (aggregate 135), entrance 60 | Both conditions fail | Not eligible | Rejected | Lowest-ranked candidate; confirms no ineligible candidate enters the ranking. |
| 8 | B.Tech ECE comparison | Minimum aggregate 160, minimum 50 per subject | Seven of eight candidates qualify | ECE eligible count 7 | Comparison report | Shows the same engine with different thresholds produces a different eligibility outcome, so thresholds are data and not logic. |

**Result:** all 8 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 20.2: Console output produced by running `python3 20_admission_engine.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 20: UNIVERSITY ADMISSION DECISION ENGINE
=================================================================
*****************************************************************
Course: B.Tech CSE
Min aggregate: 180/300   Min each subject: 60   Seats: 3
-----------------------------------------------------------------
Aarav Sharma: Agg 243  Entrance 92  -> ELIGIBLE
Priya Patel: Agg 180  Entrance 75  -> NOT ELIGIBLE (subject below minimum)
Rohan Reddy: Agg 263  Entrance 95  -> ELIGIBLE
Sneha Iyer: Agg 135  Entrance 60  -> NOT ELIGIBLE (subject below minimum, aggregate below minimum)
Vikram Singh: Agg 203  Entrance 80  -> ELIGIBLE
Ananya Rao: Agg 243  Entrance 88  -> ELIGIBLE
Karan Mehta: Agg 165  Entrance 70  -> NOT ELIGIBLE (subject below minimum, aggregate below minimum)
Divya Nair: Agg 277  Entrance 98  -> ELIGIBLE

-----------------------------------------------------------------
RANKING ELIGIBLE CANDIDATES (Bubble Sort)
Tie-breaking: 1) Aggregate  2) Entrance  3) Maths  4) Name (A-Z)
-----------------------------------------------------------------
Rank 1: Divya Nair  Agg: 277  Entrance: 98  Maths: 95  [SELECTED]
Rank 2: Rohan Reddy  Agg: 263  Entrance: 95  Maths: 90  [SELECTED]
Rank 3: Aarav Sharma  Agg: 243  Entrance: 92  Maths: 85  [SELECTED]
Rank 4: Ananya Rao  Agg: 243  Entrance: 88  Maths: 85  [WAITLIST]
Rank 5: Vikram Singh  Agg: 203  Entrance: 80  Maths: 70  [WAITLIST]

-----------------------------------------------------------------
Total eligible: 5 out of 8
Seats available: 3

-----------------------------------------------------------------
Quick check for B.Tech ECE (Min agg 160, Min each 50):
-----------------------------------------------------------------
  Aarav Sharma -> ELIGIBLE (Agg 243)
  Priya Patel -> ELIGIBLE (Agg 180)
  Rohan Reddy -> ELIGIBLE (Agg 263)
  Vikram Singh -> ELIGIBLE (Agg 203)
  Ananya Rao -> ELIGIBLE (Agg 243)
  Karan Mehta -> ELIGIBLE (Agg 165)
  Divya Nair -> ELIGIBLE (Agg 277)
ECE eligible count: 7

=================================================================
  END OF CASE STUDY 20
=================================================================
```

## 10. Conclusion

The case study implements a complete decision engine: eligibility is a conjunction of conditions, ranking is a defined multi-key order, and allocation is a threshold on the rank.

Keeping eligibility and ranking separate was the key design decision. Ineligible candidates are removed in the first pass, so the sorting and seat allocation logic never has to handle them.

The tie between Aarav Sharma and Ananya Rao on aggregate 243 was resolved by the entrance score, which produced rank 3 and rank 4 respectively. This confirms that the tie-breaking order is implemented correctly and is not left to chance.

Priya Patel's case is the most instructive rejection: an aggregate of exactly 180 satisfies the aggregate condition but a Physics mark of 58 fails the subject condition. Requiring both conditions prevents a candidate who is weak in one subject from entering a course where that subject is essential.

Bubble sort with nested while loops was used instead of a built-in sort so that the ranking step stays within the syllabus, and the four-level comparison was written as a chain of conditions that mirrors the stated tie-breaking policy.

The ECE comparison in the same run shows that the thresholds and seat numbers are data rather than hard-coded logic, so adding a third course would require only another tuple in the course list.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Splitting a decision problem into filtering, ranking and allocation, with ranking implemented manually rather than by a library call. |
| Variables and data types | Integers for marks, aggregates and ranks; strings for names, reasons and decisions; lists for courses and candidates. |
| Operators | Addition for the aggregate, comparison operators for the subject and aggregate tests, logical AND and OR in the eligibility condition. |
| Conditional statements | Conditions for eligibility, for the reason string, and a four-level comparison chain inside the sort. |
| Loops | Nested while loops for bubble sort, a for loop over candidates, a for loop over the ranked list and a loop for the rule line. |
| Strings | Name comparison for the final tie-break and concatenated reason and decision strings. |
| Pattern generation | A loop prints the '*' rule line before the candidate table. |
| Lists and tuples | Courses and candidates are lists of tuples; the eligible list stores (name, aggregate, entrance, maths) tuples. |
| Tuple unpacking | Candidate records with five fields and course records with four fields are unpacked in the loop headers. |

---

*End of Case Study 20.*
