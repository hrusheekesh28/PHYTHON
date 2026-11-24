# Case Study 11: Examination Result and Grace-Mark Validation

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

An examination cell receives the marks of every student in five subjects. Each subject is marked out of 100 and a student must score at least 40 marks in every subject to be declared pass. To reduce unfair failures caused by a very small shortfall, the university allows grace marks, but under strict limits: a student may be given at most 5 grace marks in any one subject and at most 10 grace marks in total. Grace can never push a mark above the maximum, and it can never be used to rescue a large shortfall.

The problem is to write a Python program that processes the marks of several students, applies the subject-wise pass criterion, applies the grace-mark policy within both limits, and then produces a final classification for each student based on the percentage obtained after grace. The program must be able to prove, for every student, exactly how much grace was given and in which subjects.

## 2. Objectives

The main objective is to design a Python program that processes examination marks across several subjects with a grace-mark policy using only the topics covered in the assigned syllabus. The specific objectives are:

1. Apply a subject-wise pass criterion (40% of maximum marks) to every subject.
2. Apply a grace-mark policy that is bounded both per subject and per student.
3. Guarantee that no final mark ever exceeds the maximum marks of that subject.
4. Produce a final classification (Distinction / First Class / Second Class / Pass / Fail).

**Syllabus topics exercised:** nested lists, tuples, tuple unpacking, for loop, nested if-else, integer division.

## 3. Assumptions

- Every subject carries the same maximum of 100 marks; the program reads the maximum from the data so it can vary.
- A subject is passed only if the final mark is at least 40% of that subject's maximum.
- Grace marks are given only when the shortfall is 5 marks or less in that subject.
- A student may receive at most 10 grace marks in total across all subjects.
- Grace is awarded subject by subject in the order the subjects appear in the data.
- A student with even one failed subject after applying grace fails the whole examination.
- Classification thresholds: Distinction = 75% and above, First Class = 60% to 74%, Second Class = 50% to 59%, Pass = 40% to 49%.
- Percentage is computed with integer division, so results are reported in whole numbers.
- Input data is stored in the program as a nested list (the syllabus does not include file handling).

## 4. Algorithm

1. START.
2. Set PASS_PERCENT = 40, GRACE_LIMIT = 5, TOTAL_GRACE_LIMIT = 10, DISTINCTION = 75, FIRST_CLASS = 60, SECOND_CLASS = 50.
3. Store the student data as a nested list: each student is [name, [(subject, max_marks, marks), ...]].
4. Repeat for each student in the list:
    - Unpack the student record into name and subjects.
    - Set total_max = 0, total_obtained = 0, total_grace_used = 0, failed_subjects = 0, grace_subjects = [].
    - Repeat for each subject tuple:
    - Unpack subject, max_marks and marks.
    - Compute pass_marks = max_marks * 40 // 100.
    - If marks < pass_marks then:
    - Compute shortfall = pass_marks - marks.
    - If shortfall <= GRACE_LIMIT and total_grace_used + shortfall <= TOTAL_GRACE_LIMIT then give grace: final_marks = marks + shortfall, total_grace_used = total_grace_used + shortfall, record the subject name.
    - Otherwise only increase failed_subjects by 1 and keep final_marks = marks.
    - Otherwise final_marks = marks.
    - If final_marks > max_marks then set final_marks = max_marks (safety cap).
    - Add max_marks to total_max and final_marks to total_obtained.
    - Print the subject line with original marks, grace given, final marks and PASS/FAIL.
    - End of subject loop.
    - Compute percentage = total_obtained * 100 // total_max.
    - If failed_subjects > 0 then result = 'FAIL'.
    - Else if percentage >= 75 then result = 'PASS - Distinction'.
    - Else if percentage >= 60 then result = 'PASS - First Class'.
    - Else if percentage >= 50 then result = 'PASS - Second Class'.
    - Else result = 'PASS'.
    - Print total, percentage, grace used, grace subjects and the result.
5. End of student loop.
6. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 11](flowchart.png)

*Figure 11.1: Flowchart for Examination Result and Grace-Mark Validation*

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
    PASS_PERCENT <- 40
    GRACE_LIMIT <- 5
    TOTAL_GRACE_LIMIT <- 10
    students <- nested list of student records

    FOR EACH student IN students DO
        name, subjects <- student
        total_max <- 0
        total_obtained <- 0
        total_grace_used <- 0
        failed_subjects <- 0
        grace_subjects <- []

        FOR EACH (subject, max_marks, marks) IN subjects DO
            pass_marks <- max_marks * PASS_PERCENT / 100
            final_marks <- marks
            grace_given <- 0

            IF marks < pass_marks THEN
                shortfall <- pass_marks - marks
                IF shortfall <= GRACE_LIMIT AND
                   total_grace_used + shortfall <= TOTAL_GRACE_LIMIT THEN
                    grace_given <- shortfall
                    final_marks <- marks + grace_given
                    total_grace_used <- total_grace_used + grace_given
                    APPEND subject TO grace_subjects
                ELSE
                    failed_subjects <- failed_subjects + 1
                END IF
            END IF

            IF final_marks > max_marks THEN
                final_marks <- max_marks
            END IF

            total_max <- total_max + max_marks
            total_obtained <- total_obtained + final_marks
            DISPLAY subject, marks, grace_given, final_marks
        END FOR

        percentage <- total_obtained * 100 / total_max
        IF failed_subjects > 0 THEN
            result <- 'FAIL'
        ELSE IF percentage >= 75 THEN
            result <- 'PASS - Distinction'
        ELSE IF percentage >= 60 THEN
            result <- 'PASS - First Class'
        ELSE IF percentage >= 50 THEN
            result <- 'PASS - Second Class'
        ELSE
            result <- 'PASS'
        END IF
        DISPLAY total, percentage, grace used, result
    END FOR
END
```

## 7. Python Source Code

File: [`11_examination_result.py`](11_examination_result.py)

```python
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
```

## 8. Test Cases

The program was executed five times conceptually and once in practice with the five students stored in the source file. Each student deliberately exercises a different branch of the grace-mark policy.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Aarav Sharma | Mathematics 38/100 | Shortfall = 2, inside grace limit | Grace +2 given, final 40, subject PASS | Pass | Both conditions of the grace policy were true, so exactly the shortfall was granted and the final mark became 40. |
| 2 | Priya Patel | Mathematics 35, Physics 36 | Two shortfalls of 5 and 4, total 9 | Grace +5 and +4, total grace 9 <= 10 | Second Class | Subject-wise grace is allowed for more than one subject while the running total stays within 10. |
| 3 | Vikram Singh | Physics 39/100 | Shortfall = 1 | Grace +1, total grace 1 | Second Class | A one-mark shortfall is the smallest grace case and confirms the boundary marks < pass_marks. |
| 4 | Sneha Iyer | Mathematics 30, Physics 28 | Shortfalls 10 and 12 exceed GRACE_LIMIT | No grace given, both subjects remain FAIL | Fail | Grace is never granted when the shortfall is larger than 5; the student fails. |
| 5 | Rohan Reddy | All subjects above 75 | No shortfall anywhere | Grace 0, total 439/500 = 87% | Distinction | The no-grace path and the top classification branch were both exercised. |
| 6 | Boundary case (mental trace) | Marks exactly 40/100 | marks < pass_marks is false (40 < 40) | No grace needed, subject PASS | Pass | Confirms that a mark equal to the pass mark is a pass, not a grace case. |

**Result:** all 6 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 11.2: Console output produced by running `python3 11_examination_result.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 11: EXAMINATION RESULT & GRACE-MARK VALIDATION
=================================================================
*****************************************************************

Student: Aarav Sharma
-----------------------------------------------------------------
Mathematics: 38/100  Grace: +2  Final: 40  [PASS]
Physics: 72/100  Grace: +0  Final: 72  [PASS]
Chemistry: 65/100  Grace: +0  Final: 65  [PASS]
English: 81/100  Grace: +0  Final: 81  [PASS]
Computer Science: 90/100  Grace: +0  Final: 90  [PASS]
-----------------------------------------------------------------
Total: 348/500  (69%)
Grace used: 2 marks in 1 subject(s)
Grace subjects: Mathematics
Result: PASS - First Class

Student: Priya Patel
-----------------------------------------------------------------
Mathematics: 35/100  Grace: +5  Final: 40  [PASS]
Physics: 36/100  Grace: +4  Final: 40  [PASS]
Chemistry: 70/100  Grace: +0  Final: 70  [PASS]
English: 55/100  Grace: +0  Final: 55  [PASS]
Computer Science: 62/100  Grace: +0  Final: 62  [PASS]
-----------------------------------------------------------------
Total: 267/500  (53%)
Grace used: 9 marks in 2 subject(s)
Grace subjects: Mathematics, Physics
Result: PASS - Second Class

Student: Rohan Reddy
-----------------------------------------------------------------
Mathematics: 85/100  Grace: +0  Final: 85  [PASS]
Physics: 88/100  Grace: +0  Final: 88  [PASS]
Chemistry: 79/100  Grace: +0  Final: 79  [PASS]
English: 92/100  Grace: +0  Final: 92  [PASS]
Computer Science: 95/100  Grace: +0  Final: 95  [PASS]
-----------------------------------------------------------------
Total: 439/500  (87%)
Grace used: 0 marks in 0 subject(s)
Result: PASS - Distinction

Student: Sneha Iyer
-----------------------------------------------------------------
Mathematics: 30/100  Grace: +0  Final: 30  [FAIL]
Physics: 28/100  Grace: +0  Final: 28  [FAIL]
Chemistry: 45/100  Grace: +0  Final: 45  [PASS]
English: 52/100  Grace: +0  Final: 52  [PASS]
Computer Science: 41/100  Grace: +0  Final: 41  [PASS]
-----------------------------------------------------------------
Total: 196/500  (39%)
Grace used: 0 marks in 0 subject(s)
Result: FAIL

Student: Vikram Singh
-----------------------------------------------------------------
Mathematics: 40/100  Grace: +0  Final: 40  [PASS]
Physics: 39/100  Grace: +1  Final: 40  [PASS]
Chemistry: 60/100  Grace: +0  Final: 60  [PASS]
English: 48/100  Grace: +0  Final: 48  [PASS]
Computer Science: 70/100  Grace: +0  Final: 70  [PASS]
-----------------------------------------------------------------
Total: 258/500  (51%)
Grace used: 1 marks in 1 subject(s)
Grace subjects: Physics
Result: PASS - Second Class

=================================================================
  END OF CASE STUDY 11
=================================================================
```

## 10. Conclusion

The case study successfully demonstrates how a real academic result-processing rule can be expressed with only the syllabus constructs: variables, lists, nested lists, tuples, tuple unpacking, loops and nested conditional statements.

The grace-mark policy was implemented exactly as a two-level guard: a per-subject limit of 5 marks and a per-student limit of 10 marks, processed for one subject at a time while a running total is maintained.

The bound 'final marks must never exceed maximum marks' was enforced explicitly by a safety check after grace is added, and by computing grace only as the exact shortfall, so an inflated total cannot occur.

Test runs confirmed that every branch of the policy behaves as intended: shortfall within limit, two small shortfalls in one student, a one-mark shortfall, a shortfall beyond limit, a mark exactly on the pass line, and a distinction-level student.

The main limitation is that grace is allocated in subject order rather than by a prioritisation rule. In a real examination system a subject such as Mathematics might be prioritised. The structure of the program already supports this: the subjects only need to be arranged in the desired order before the loop begins.

A second limitation is the absence of file handling, which is outside the assigned syllabus, so the marks are part of the source file. The same logic would work unchanged if the nested list were later filled from a file or a form.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Decomposition of the result-processing task into subject checking, grace allocation, totalling and classification. |
| Variables and data types | Integers for marks and limits, strings for names and status, lists for collections, tuples for fixed subject records. |
| Operators | Arithmetic (+, -), comparison (<, >=), logical (and) and augmented assignment (+=). |
| Conditional statements | Nested if-else for the two grace limits and a separate if-else chain for classification. |
| Loops | for loop over students, inner for loop over subjects, and a for loop used for pattern generation. |
| Strings | String concatenation and comparison used to build every printed line;  |
| Pattern generation | A loop prints a 65-character '*' separator line before the table. |
| Lists and nested lists | The student record is a nested list: [name, [(subject, max, marks), ...]]. |
| Tuples and unpacking | Each subject is a tuple unpacked as subject, max_marks, marks inside the inner loop. |

---

*End of Case Study 11.*
