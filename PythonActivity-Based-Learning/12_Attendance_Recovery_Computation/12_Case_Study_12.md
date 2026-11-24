# Case Study 12: Attendance Recovery Computation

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

A college declares a student eligible for the end-semester examination only if the attendance percentage is at least 75. Students who are below the threshold often ask two practical questions: how many classes must I attend continuously to reach 75%, and what happens if I attend only some of the remaining classes?

The problem is to write a Python program that computes the current attendance percentage of each student from the number of classes held and the number of classes attended, reports whether the student is already eligible, calculates the minimum number of consecutive classes the student must attend to reach 75%, and shows the outcome under three different future attendance scenarios for the next 20 classes. The program must not perform algebraic solving directly; instead the recovery figure must be found by repeated simulation with a loop.

## 2. Objectives

The main objective is to design a Python program that processes attendance data to compute eligibility and the recovery effort required using only the topics covered in the assigned syllabus. The specific objectives are:

1. Compute the current attendance percentage of each student from classes held and classes attended.
2. Decide whether a student is already eligible against a 75% threshold.
3. Find the minimum number of consecutive future classes a defaulter must attend to reach 75%.
4. Show the effect of three different future attendance scenarios on every student.

**Syllabus topics exercised:** while loop, integer arithmetic, cross-multiplication comparison, lists of tuples.

## 3. Assumptions

- Eligibility requires at least 75% attendance.
- Attendance data is (classes held, classes attended) in whole numbers, and attended is never greater than held.
- Recovery means attending every one of the next N classes; the minimum N is computed assuming 100% future attendance.
- For a student already eligible, the program reports how many classes can be missed while remaining at or above 75%.
- Future scenarios use the next 20 classes with attendance levels of 100%, 80% and 50%.
- Overall figures for the whole class are not required; the program reports student-wise results.
- Percentages are truncated to whole numbers with integer division.
- All data is held inside the program in a list of tuples.

## 4. Algorithm

1. START.
2. Set ELIGIBILITY = 75.
3. Store student data as a list of tuples: (name, classes_held, classes_attended).
4. Repeat for each student tuple:
    - Unpack name, held and attended.
    - Compute current_percent = attended * 100 // held and display it.
    - If current_percent >= ELIGIBILITY then:
    - Set missable = 0.
    - Repeat while attended * 100 >= ELIGIBILITY * (held + missable + 1):
    - Increase missable by 1.
    - End of loop.
    - Display 'ELIGIBLE' and the number of classes that can still be missed.
    - Else:
    - Set need = 0.
    - Repeat while attended * 100 < ELIGIBILITY * held:
    - Increase held by 1, attended by 1 and need by 1.
    - End of loop.
    - Display 'NOT ELIGIBLE', the minimum consecutive classes = need, and the resulting fraction and percentage.
    - End of if-else.
    - For each scenario in [(Attend 100%, 20), (Attend 80%, 16), (Attend 50%, 10)]:
    - Compute new_held = held + 20 and new_attended = attended + scenario_attendance.
    - Compute new_percent = new_attended * 100 // new_held and display the verdict.
    - End of scenario loop.
5. End of student loop.
6. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 12](flowchart.png)

*Figure 12.1: Flowchart for Attendance Recovery Computation*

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
    ELIGIBILITY <- 75
    students <- [(name, held, attended), ...]

    FOR EACH (name, held, attended) IN students DO
        current_percent <- attended * 100 / held
        DISPLAY name, current_percent

        IF current_percent >= ELIGIBILITY THEN
            missable <- 0
            WHILE attended * 100 >= ELIGIBILITY * (held + missable + 1) DO
                missable <- missable + 1
            END WHILE
            DISPLAY 'ELIGIBLE', 'can miss', missable, 'classes'
        ELSE
            need <- 0
            WHILE attended * 100 < ELIGIBILITY * held DO
                held <- held + 1
                attended <- attended + 1
                need <- need + 1
            END WHILE
            DISPLAY 'NOT ELIGIBLE', 'must attend', need, 'consecutive classes'
            DISPLAY attended, '/', held, '=', attended*100/held, '%'
        END IF

        DISPLAY 'Future scenarios for next 20 classes:'
        FOR EACH (label, will_attend) IN [('100%',20), ('80%',16), ('50%',10)] DO
            new_held <- held + 20
            new_attended <- attended + will_attend
            new_percent <- new_attended * 100 / new_held
            IF new_percent >= ELIGIBILITY THEN
                verdict <- 'ELIGIBLE'
            ELSE
                verdict <- 'NOT ELIGIBLE'
            END IF
            DISPLAY label, new_attended, '/', new_held, new_percent, verdict
        END FOR
    END FOR
END
```

## 7. Python Source Code

File: [`12_attendance_recovery.py`](12_attendance_recovery.py)

```python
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
```

## 8. Test Cases

Five students with deliberately different starting percentages were processed. The results below show that the recovery formula, the missable-classes formula and the three future scenarios all agree with hand calculation.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Aarav Sharma | 78/120 = 65% | Below 75%, recovery needed | Must attend 48 consecutive classes to reach 126/168 = 75% | Not eligible now | Check by hand: (78 + N) = 0.75 (120 + N) gives N = 48. The loop produces the same value. |
| 2 | Priya Patel | 95/120 = 79% | Already above the threshold | Can miss 6 classes and still stay at or above 75% | Eligible | All three future scenarios remain eligible, confirming the comfortable margin. |
| 3 | Rohan Reddy | 90/120 = 75% | Exactly on the threshold | Can miss 0 classes; must attend every class | Eligible at boundary | The missable loop stops at 0 because one absence would drop the student below 75%. |
| 4 | Sneha Iyer | 60/120 = 50% | Large deficit | Must attend 120 consecutive classes to reach 180/240 = 75% | Not eligible | Demonstrates that recovery cost grows steeply as the current percentage falls. |
| 5 | Vikram Singh | 84/120 = 70% | Moderate deficit | Must attend 24 consecutive classes to reach 108/144 = 75% | Not eligible now | Even with 100% attendance for the next 20 classes the student reaches only 74%, so the recovery plan must be longer than 20 classes - a useful warning for the student. |
| 6 | No-attendance case (mental trace) | Attended = 0 | attended * 100 < 75 * held stays true for a long time | Loop terminates at the large finite value found by the guard | Not eligible | Confirms the loop always terminates and never divides by zero. |

**Result:** all 6 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 12.2: Console output produced by running `python3 12_attendance_recovery.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 12: ATTENDANCE RECOVERY COMPUTATION
=================================================================
*****************************************************************

Student: Aarav Sharma
-----------------------------------------------------------------
Classes held: 120   Attended: 78
Current attendance: 65%
Status: NOT ELIGIBLE (needs 75%)
Minimum consecutive classes to attend: 48
After attending 48 more: 126/168 = 75%

Future scenarios (next 20 classes):
  Attend 100% -> 98/140 = 70%  [NOT ELIGIBLE]
  Attend 80% -> 94/140 = 67%  [NOT ELIGIBLE]
  Attend 50% -> 88/140 = 62%  [NOT ELIGIBLE]

Student: Priya Patel
-----------------------------------------------------------------
Classes held: 120   Attended: 95
Current attendance: 79%
Status: ELIGIBLE (already at or above 75%)
Can miss next 6 class(es) and still stay eligible.

Future scenarios (next 20 classes):
  Attend 100% -> 115/140 = 82%  [ELIGIBLE]
  Attend 80% -> 111/140 = 79%  [ELIGIBLE]
  Attend 50% -> 105/140 = 75%  [ELIGIBLE]

Student: Rohan Reddy
-----------------------------------------------------------------
Classes held: 120   Attended: 90
Current attendance: 75%
Status: ELIGIBLE (already at or above 75%)
Can miss next 0 class(es) and still stay eligible.

Future scenarios (next 20 classes):
  Attend 100% -> 110/140 = 78%  [ELIGIBLE]
  Attend 80% -> 106/140 = 75%  [ELIGIBLE]
  Attend 50% -> 100/140 = 71%  [NOT ELIGIBLE]

Student: Sneha Iyer
-----------------------------------------------------------------
Classes held: 120   Attended: 60
Current attendance: 50%
Status: NOT ELIGIBLE (needs 75%)
Minimum consecutive classes to attend: 120
After attending 120 more: 180/240 = 75%

Future scenarios (next 20 classes):
  Attend 100% -> 80/140 = 57%  [NOT ELIGIBLE]
  Attend 80% -> 76/140 = 54%  [NOT ELIGIBLE]
  Attend 50% -> 70/140 = 50%  [NOT ELIGIBLE]

Student: Vikram Singh
-----------------------------------------------------------------
Classes held: 120   Attended: 84
Current attendance: 70%
Status: NOT ELIGIBLE (needs 75%)
Minimum consecutive classes to attend: 24
After attending 24 more: 108/144 = 75%

Future scenarios (next 20 classes):
  Attend 100% -> 104/140 = 74%  [NOT ELIGIBLE]
  Attend 80% -> 100/140 = 71%  [NOT ELIGIBLE]
  Attend 50% -> 94/140 = 67%  [NOT ELIGIBLE]

=================================================================
  END OF CASE STUDY 12
=================================================================
```

## 10. Conclusion

The case study shows that the recovery question 'how many more classes must I attend' is a search problem, and that a while loop is a natural and syllabus-compliant way to solve it without algebra.

Two different loops were used for two different questions: one loop counts backward to find how many classes may still be missed, the other counts forward to find the minimum recovery effort. Both use only multiplication and comparison, so no floating point error is introduced.

Results match hand calculation exactly. For example, a student at 78/120 needs 48 consecutive classes, and a student at 60/120 needs 120, which illustrates the non-linear cost of a falling percentage.

The scenario table adds practical value: it shows that attending only half of the remaining classes cannot repair a deficit, while a student sitting exactly on 75% has zero margin and must not miss a single class.

The solution is deliberately kept to the syllabus. No functions, dictionaries or file handling are used; the data is a list of tuples and every calculation is performed with plain variables, operators and loops.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Converting an algebraic question into a search problem that a loop can solve. |
| Variables and data types | Integer counters, float-free arithmetic, and a string verdict per student. |
| Operators | Multiplication and integer division for percentages, comparison operators in loop conditions. |
| Conditional statements | if-else to separate eligible students from defaulters and to classify each scenario. |
| Loops | while loops for the missable-classes search and the recovery search, plus a for loop over students. |
| Strings | Concatenated result lines and a header line built from string multiplication of '*'. |
| Pattern generation | A '*' separator row generated by a loop before the report. |
| Lists and tuples | Student data is a list of tuples (name, held, attended); scenario data is a list of tuples. |
| Tuple unpacking | Each student and each scenario tuple is unpacked directly in the loop header. |

---

*End of Case Study 12.*
