# Case Study 17: Student Performance Trend Analysis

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

A school conducts three assessments in each subject during a term. Teachers want more than a single average: they want to know whether a student is improving or declining in each subject, which subjects are consistently weak, and how the student should be classified overall.

The problem is to write a Python program that, for each student and each subject, compares the first and the latest assessment to compute the improvement or decline, computes the subject average, marks a subject as consistently weak if the average is below 40 or if every assessment is below the pass mark, and then classifies the student as Excellent, Good, Needs Improvement or At Risk based on the overall average. The program must store several subjects and several assessments per subject, so a nested data structure is required.

## 2. Objectives

The main objective is to design a Python program that processes assessment scores of several subjects to detect trends and classify students using only the topics covered in the assigned syllabus. The specific objectives are:

1. Compare the first and the latest assessment score of every subject to identify improvement or decline.
2. Compute a subject average across all assessments.
3. Identify subjects that are consistently weak using an average condition and a 'all scores below pass mark' condition.
4. Classify each student overall according to defined performance bands.

**Syllabus topics exercised:** nested lists, tuples, tuple unpacking, nested loops, logical OR conditions, if-elif-else.

## 3. Assumptions

- Three assessments are available per subject, stored in chronological order.
- Trend is measured as the difference between the third and the first score, so the middle assessment does not affect the sign of the trend.
- A subject average below 40 is treated as weak.
- A subject is also treated as consistently weak if every assessment in that subject is below the pass mark of 40, even when the average is 40 or above.
- Overall average is computed as the total of the latest marks divided by the number of assessments, using integer division.
- Classification bands: Excellent 75 and above, Good 60 to 74, Needs Improvement 40 to 59, At Risk below 40.
- All students have the same number and set of subjects in this data set.

## 4. Algorithm

1. START.
2. Set WEAK_THRESHOLD = 40 and PASS_MARK = 40.
3. Store the data as a nested list: [student_name, [(subject, [exam1, exam2, exam3]), ...]].
4. Repeat for each student:
    - Unpack the student record into name and subjects.
    - Set overall_total = 0, overall_count = 0, improving = 0, declining = 0 and an empty weak list.
    - Repeat for each subject tuple:
    - Unpack subject and scores.
    - Compute change = scores[2] - scores[0].
    - Compute total of the three scores and average = total // 3.
    - Add the total to overall_total and add 3 to overall_count.
    - If change > 0 then trend = IMPROVING and increase improving.
    - Else if change < 0 then trend = DECLINING and increase declining.
    - Else trend = STABLE.
    - Set weak = True if average < WEAK_THRESHOLD.
    - Repeat over the scores and set all_below = False if any score >= PASS_MARK.
    - If all_below is True then set weak = True.
    - If weak is True then append the subject to the weak list.
    - Display the scores, average, trend and the weak flag.
    - End of subject loop.
    - Compute overall_average = overall_total // overall_count.
    - Classify the student with nested if-else into Excellent, Good, Needs Improvement or At Risk.
    - Display the overall average, the improving and declining counts, the weak subjects and the classification.
5. End of student loop.
6. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 17](flowchart.png)

*Figure 17.1: Flowchart for Student Performance Trend Analysis*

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
    WEAK_THRESHOLD <- 40
    PASS_MARK <- 40
    students <- [[name, [(subject, [e1, e2, e3]), ...]], ...]

    FOR EACH student IN students DO
        name, subjects <- student
        overall_total <- 0
        overall_count <- 0
        improving <- 0
        declining <- 0
        weak_subjects <- []

        FOR EACH (subject, scores) IN subjects DO
            first <- scores[0]
            last <- scores[2]
            change <- last - first
            total <- 0
            FOR EACH s IN scores DO
                total <- total + s
            END FOR
            average <- total / 3
            overall_total <- overall_total + total
            overall_count <- overall_count + 3

            IF change > 0 THEN
                trend <- 'IMPROVING'
                improving <- improving + 1
            ELSE IF change < 0 THEN
                trend <- 'DECLINING'
                declining <- declining + 1
            ELSE
                trend <- 'STABLE'
            END IF

            weak <- FALSE
            IF average < WEAK_THRESHOLD THEN weak <- TRUE
            all_below <- TRUE
            FOR EACH s IN scores DO
                IF s >= PASS_MARK THEN all_below <- FALSE
            END FOR
            IF all_below = TRUE THEN weak <- TRUE
            IF weak = TRUE THEN APPEND subject TO weak_subjects

            DISPLAY subject, scores, average, trend, weak
        END FOR

        overall_average <- overall_total / overall_count
        IF overall_average >= 75 THEN
            classification <- 'Excellent'
        ELSE IF overall_average >= 60 THEN
            classification <- 'Good'
        ELSE IF overall_average >= 40 THEN
            classification <- 'Needs Improvement'
        ELSE
            classification <- 'At Risk - Intervention Required'
        END IF

        DISPLAY overall_average, improving, declining, weak_subjects, classification
    END FOR
END
```

## 7. Python Source Code

File: [`17_performance_trend.py`](17_performance_trend.py)

```python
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
```

## 8. Test Cases

Four students with clearly different profiles were analysed: a steady improver, a strong performer, a student whose only weakness is one subject, and a student in decline across two subjects.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Aarav Sharma | Maths 45 to 78, Physics 70 to 75, Chemistry 55 to 58 | All three trends positive | Overall 63%, 3 improving, no weak subjects | Good | A large improvement of 33 marks in Mathematics still leaves the student in the Good band, not Excellent. |
| 2 | Priya Patel | Maths 38 to 40 average 37 | Average below 40 | Maths flagged WEAK although the trend is improving | Needs Improvement | Proves that trend and level are independent: a student can improve and still be weak in that subject. |
| 3 | Rohan Reddy | All subjects in the 78 to 92 range | All trends positive | Overall 83%, no weak subjects | Excellent | Validates the top classification branch. |
| 4 | Sneha Iyer | Maths 30 to 28, Physics 35 to 30 | Two declining subjects | Both flagged WEAK, declining count = 2 | At Risk - Intervention Required | Validates the bottom classification branch and the declining counter. |
| 5 | Consistently-weak rule | Scores 30, 39, 42 with average 37 (mental trace) | Average below 40 | Flagged WEAK | Detected | If instead the scores are 41, 42, 43 the average is 42 and the subject is not flagged, which confirms the threshold arithmetic. |
| 6 | All-below-pass rule | Scores 35, 38, 39 with average 37 vs scores 30, 45, 45 with average 40 | Second case has average exactly 40 but one score above pass | First case weak by both rules; second case not weak | Boundary verified | Shows the second rule is a genuine additional test and not a duplicate of the average test. |

**Result:** all 6 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 17.2: Console output produced by running `python3 17_performance_trend.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 17: STUDENT PERFORMANCE TREND ANALYSIS
=================================================================
*****************************************************************

Student: Aarav Sharma
-----------------------------------------------------------------
Mathematics: [45, 62, 78]  Avg: 61  IMPROVING (+33)
Physics: [70, 72, 75]  Avg: 72  IMPROVING (+5)
Chemistry: [55, 60, 58]  Avg: 57  IMPROVING (+3)
-----------------------------------------------------------------
Overall average: 63%
Improving subjects: 3   Declining: 0
Consistently weak subjects: None
Classification: Good

Student: Priya Patel
-----------------------------------------------------------------
Mathematics: [38, 35, 40]  Avg: 37  IMPROVING (+2)  [WEAK]
Physics: [42, 45, 44]  Avg: 43  IMPROVING (+2)
Chemistry: [70, 75, 80]  Avg: 75  IMPROVING (+10)
-----------------------------------------------------------------
Overall average: 52%
Improving subjects: 3   Declining: 0
Consistently weak subjects: Mathematics
Classification: Needs Improvement

Student: Rohan Reddy
-----------------------------------------------------------------
Mathematics: [85, 88, 92]  Avg: 88  IMPROVING (+7)
Physics: [80, 82, 85]  Avg: 82  IMPROVING (+5)
Chemistry: [78, 80, 83]  Avg: 80  IMPROVING (+5)
-----------------------------------------------------------------
Overall average: 83%
Improving subjects: 3   Declining: 0
Consistently weak subjects: None
Classification: Excellent

Student: Sneha Iyer
-----------------------------------------------------------------
Mathematics: [30, 32, 28]  Avg: 30  DECLINING (-2)  [WEAK]
Physics: [35, 33, 30]  Avg: 32  DECLINING (-5)  [WEAK]
Chemistry: [40, 38, 42]  Avg: 40  IMPROVING (+2)
-----------------------------------------------------------------
Overall average: 34%
Improving subjects: 1   Declining: 2
Consistently weak subjects: Mathematics, Physics
Classification: At Risk - Intervention Required

=================================================================
  END OF CASE STUDY 17
=================================================================
```

## 10. Conclusion

The case study shows that performance analysis needs more than one measure. Trend answers 'is the student getting better', while level answers 'is the student good enough', and the program reports them separately.

This separation is the most important result: Priya Patel is improving in Mathematics yet is still below the weak threshold, and a student can decline while remaining well above it. A single number would have hidden both situations.

The 'consistently weak' definition was deliberately made a compound test of two conditions joined with a logical OR, which required only if-else logic and a small helper loop over the scores.

The overall average was computed from the total of all assessments divided by their count, and the four classification bands were implemented as a nested if-else chain that always assigns exactly one class.

All four classifications were exercised by the data set, so every branch of the decision structure is covered by a test case.

The nested list and tuple structure keeps the data self-describing: a student holds subjects, and a subject holds its own list of scores. Nothing outside the syllabus is needed to traverse it.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Separating the measurement of trend from the measurement of level, then combining them into a classification rule. |
| Variables and data types | Integers for marks and averages, strings for trend labels and classifications, lists for scores and weak subjects. |
| Operators | Subtraction for trend, integer division for averages, comparison operators, and a logical OR joining the two weakness tests. |
| Conditional statements | if-else-if chains for the trend label and for the four classification bands. |
| Loops | Nested loops: students, then subjects, then the score list; plus a loop to print the rule line. |
| Strings | Trend labels, the WEAK flag text and the joined list of weak subjects. |
| Pattern generation | A '*' rule line generated by a loop before the report body. |
| Lists and nested lists | The data is a nested list: a student list holding subject tuples that in turn hold score lists. |
| Tuples and unpacking | Each (subject, scores) tuple is unpacked in the loop header. |

---

*End of Case Study 17.*
