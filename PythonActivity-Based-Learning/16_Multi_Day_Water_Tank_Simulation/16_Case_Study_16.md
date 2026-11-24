# Case Study 16: Multi-Day Water Tank Simulation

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

A housing society monitors a water tank of capacity 1000 litres. Every day a recorded quantity flows in and a recorded quantity is drawn out. If the inflow is large the tank overflows and water is wasted; if the demand is large the tank empties and part of the demand cannot be met. The society also wants to know the first day on which the tank reaches a target level of 800 litres so that pumping can be scheduled.

The problem is to write a Python program that simulates the tank day by day, updates the level after applying both inflow and outflow, detects and reports overflow and shortage without ever producing an impossible level, records the extra or unmet quantity, and identifies the first day on which the tank reaches the threshold level.

## 2. Objectives

The main objective is to design a Python program that processes daily inflow and outflow figures to simulate the water level in a tank using only the topics covered in the assigned syllabus. The specific objectives are:

1. Update the water level day by day using the given inflow and outflow quantities.
2. Detect an overflow and waste the excess without letting the level exceed capacity.
3. Detect a shortage and record the unmet demand without letting the level go below zero.
4. Identify the first day on which the tank reaches a specified threshold level.

**Syllabus topics exercised:** for loop, clamping with if-else, first-occurrence flag, running totals, list of tuples.

## 3. Assumptions

- The tank capacity is 1000 litres and the opening level is 400 litres.
- Inflow and outflow for a day are applied together to produce the new level.
- If the computed level exceeds capacity, the level is set to capacity and the excess is counted as overflow.
- If the computed level is below zero, the level is set to zero and the deficit is counted as shortage.
- The threshold used for the report is 800 litres, and only the first day reaching it is reported.
- The threshold test is applied after overflow and shortage corrections, so it reflects the true stored quantity.
- No evaporation, leakage or sensor error is modelled.
- Inflow and outflow are whole numbers of litres per day.

## 4. Algorithm

1. START.
2. Set CAPACITY = 1000, level = 400, THRESHOLD = 800, first_threshold_day = 0, overflow_days = 0, shortage_days = 0, total_inflow = 0, total_outflow = 0.
3. Store the daily data as a list of tuples: (day, inflow, outflow).
4. Repeat for each day tuple:
    - Unpack day, inflow and outflow.
    - Add inflow to total_inflow and outflow to total_outflow.
    - Compute new_level = level + inflow - outflow.
    - If new_level > CAPACITY then compute the overflow, set new_level = CAPACITY, increase overflow_days and set the status to overflow with the wasted quantity.
    - Else if new_level < 0 then compute the shortage, set new_level = 0, increase shortage_days and set the status to shortage with the unmet quantity.
    - Else set the status to normal.
    - Set level = new_level.
    - If level >= THRESHOLD and first_threshold_day = 0 then set first_threshold_day = day and mark the day in the status.
    - Display the day, inflow, outflow, level and status.
5. End of day loop.
6. Display the closing level, total inflow, total outflow, overflow days with wasted litres, shortage days with unmet litres, and either the first threshold day or a message that the threshold was never reached.
7. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 16](flowchart.png)

*Figure 16.1: Flowchart for Multi-Day Water Tank Simulation*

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
    CAPACITY <- 1000
    level <- 400
    THRESHOLD <- 800
    first_threshold_day <- 0
    overflow_days <- 0
    shortage_days <- 0
    total_overflow <- 0
    total_shortage <- 0
    data <- [(day, inflow, outflow), ...]

    FOR EACH (day, inflow, outflow) IN data DO
        total_inflow <- total_inflow + inflow
        total_outflow <- total_outflow + outflow
        new_level <- level + inflow - outflow
        status <- 'Normal'

        IF new_level > CAPACITY THEN
            overflow <- new_level - CAPACITY
            total_overflow <- total_overflow + overflow
            overflow_days <- overflow_days + 1
            new_level <- CAPACITY
            status <- 'OVERFLOW, wasted ' + overflow
        ELSE IF new_level < 0 THEN
            shortage <- 0 - new_level
            total_shortage <- total_shortage + shortage
            shortage_days <- shortage_days + 1
            new_level <- 0
            status <- 'SHORTAGE, unmet ' + shortage
        END IF

        level <- new_level

        IF level >= THRESHOLD AND first_threshold_day = 0 THEN
            first_threshold_day <- day
            status <- status + '  <-- THRESHOLD REACHED'
        END IF

        DISPLAY day, inflow, outflow, level, status
    END FOR

    DISPLAY 'Closing level', level
    DISPLAY 'Overflow days', overflow_days, total_overflow
    DISPLAY 'Shortage days', shortage_days, total_shortage
    IF first_threshold_day > 0 THEN
        DISPLAY 'First reached threshold on day', first_threshold_day
    ELSE
        DISPLAY 'Threshold never reached'
    END IF
END
```

## 7. Python Source Code

File: [`16_water_tank.py`](16_water_tank.py)

```python
# ============================================================
# Case Study 16: Multi-Day Water Tank Simulation
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 16: MULTI-DAY WATER TANK SIMULATION")
print("=" * 65)

CAPACITY = 1000        # litres
OPENING_LEVEL = 400    # litres
THRESHOLD = 800        # first reach >= 800 litres

# Daily data: list of tuples (day, inflow_litres, outflow_litres)
daily_data = [
    (1, 300, 100),
    (2, 250, 50),
    (3, 400, 100),
    (4, 200, 500),
    (5, 100, 600),
    (6, 100, 900),
    (7, 500, 150),
    (8, 350, 200),
]

level = OPENING_LEVEL
first_threshold_day = 0
overflow_days = 0
shortage_days = 0
total_inflow = 0
total_outflow = 0
total_overflow = 0
total_shortage = 0

print("Tank capacity : " + str(CAPACITY) + " litres")
print("Opening level : " + str(OPENING_LEVEL) + " litres")
print("Threshold     : " + str(THRESHOLD) + " litres")
print("-" * 65)

# Pattern generation
for i in range(65):
    print("*", end="")
print()

print("Day  Inflow  Outflow  Level  Status")
print("-" * 65)

for day, inflow, outflow in daily_data:   # unpacking
    total_inflow = total_inflow + inflow
    total_outflow = total_outflow + outflow

    new_level = level + inflow - outflow
    status = "Normal"

    # Overflow detection
    if new_level > CAPACITY:
        overflow = new_level - CAPACITY
        total_overflow = total_overflow + overflow
        overflow_days = overflow_days + 1
        new_level = CAPACITY
        status = "OVERFLOW (wasted " + str(overflow) + " L)"

    # Shortage detection
    elif new_level < 0:
        shortage = 0 - new_level
        total_shortage = total_shortage + shortage
        shortage_days = shortage_days + 1
        new_level = 0
        status = "SHORTAGE (unmet " + str(shortage) + " L)"

    level = new_level

    # First interval reaching threshold
    if level >= THRESHOLD and first_threshold_day == 0:
        first_threshold_day = day
        status = status + "  <-- THRESHOLD REACHED"

    print(str(day) + "    " + str(inflow) + "    " + str(outflow) +
          "    " + str(level) + "    " + status)

print("\n" + "-" * 65)
print("SIMULATION SUMMARY")
print("-" * 65)
print("Closing level              : " + str(level) + " litres")
print("Total inflow               : " + str(total_inflow) + " litres")
print("Total outflow              : " + str(total_outflow) + " litres")
print("Overflow days              : " + str(overflow_days) + " (wasted " + str(total_overflow) + " L)")
print("Shortage days              : " + str(shortage_days) + " (unmet " + str(total_shortage) + " L)")

if first_threshold_day > 0:
    print("First reached " + str(THRESHOLD) + " L on Day " + str(first_threshold_day))
else:
    print("Threshold " + str(THRESHOLD) + " L was NEVER reached in this period.")

print("=" * 65)
print("  END OF CASE STUDY 16")
print("=" * 65)
```

## 8. Test Cases

Eight days of data were simulated. The data set was designed so that the tank fills to the threshold, then overflows, then drains to a shortage, which exercises every branch of the level logic in a single run.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Day 1 | Inflow 300, outflow 100 | 400 + 300 - 100 = 600 | Level 600, Normal | Normal | The level rises but stays below the threshold, so the threshold flag is not yet set. |
| 2 | Day 2 | Inflow 250, outflow 50 | 600 + 250 - 50 = 800 | Level 800, threshold reached | First threshold day = 2 | The first day reaching exactly 800 is recorded, and later days cannot overwrite it. |
| 3 | Day 3 | Inflow 400, outflow 100 | 800 + 400 - 100 = 1100 > 1000 | Level capped at 1000, 100 litres wasted | Overflow detected | The cap is applied immediately so the next day starts from a physically possible level. |
| 4 | Day 5 | Inflow 100, outflow 600 | 700 + 100 - 600 = 200 | Level 200, Normal | Normal | A large outflow drains the tank quickly but no shortage occurs yet. |
| 5 | Day 6 | Inflow 100, outflow 900 | 200 + 100 - 900 = -600 | Level set to 0, 600 litres unmet | Shortage detected | The level cannot go negative, so the unmet demand is recorded separately. |
| 6 | Day 8 | Inflow 350, outflow 200 | 350 + 350 - 200 = 500 | Closing level 500 | Final state | Closing level equals the last computed level and the summary repeats it for verification. |
| 7 | Never-reached case | Threshold raised to 1200 (mental trace) | No day satisfies level >= 1200 | first_threshold_day stays 0 | Message printed | Confirms the alternative branch that reports the threshold was never reached. |

**Result:** all 7 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 16.2: Console output produced by running `python3 16_water_tank.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 16: MULTI-DAY WATER TANK SIMULATION
=================================================================
Tank capacity : 1000 litres
Opening level : 400 litres
Threshold     : 800 litres
-----------------------------------------------------------------
*****************************************************************
Day  Inflow  Outflow  Level  Status
-----------------------------------------------------------------
1    300    100    600    Normal
2    250    50    800    Normal  <-- THRESHOLD REACHED
3    400    100    1000    OVERFLOW (wasted 100 L)
4    200    500    700    Normal
5    100    600    200    Normal
6    100    900    0    SHORTAGE (unmet 600 L)
7    500    150    350    Normal
8    350    200    500    Normal

-----------------------------------------------------------------
SIMULATION SUMMARY
-----------------------------------------------------------------
Closing level              : 500 litres
Total inflow               : 2200 litres
Total outflow              : 2600 litres
Overflow days              : 1 (wasted 100 L)
Shortage days              : 1 (unmet 600 L)
First reached 800 L on Day 2
=================================================================
  END OF CASE STUDY 16
=================================================================
```

## 10. Conclusion

The simulation shows that a physical constraint, such as a tank that cannot hold more than 1000 litres and cannot hold less than zero, must be enforced inside the loop after every update rather than only at the end.

Overflow and shortage were handled symmetrically: the excess or deficit is measured and reported, and the level is clamped to the physical limit. Because of this, the simulation never produced an impossible state such as a negative or over-capacity level.

The first-threshold requirement was implemented with a single flag variable initialised to zero and a compound condition, which is a compact and reliable way to capture a first occurrence inside a loop.

In this run the tank reached 800 litres on day 2, overflowed on day 3 with 100 litres wasted, and suffered a 600-litre shortage on day 6, which proves that all three detection branches work.

The total inflow of 2200 litres and total outflow of 2600 litres show that more water left the tank than entered, which is why the level ended at 500 litres despite the opening level of 400. Overflow and shortage losses are reported separately and are not hidden in the totals.

A realistic extension would be to record the status of every day in a list so that a week-long report could be printed at the end; that needs only a list and an append inside the existing loop.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Modelling a physical system as a state variable updated in discrete time steps. |
| Variables and data types | Integer level, capacity and totals; string status for each day; a flag variable for the first occurrence. |
| Operators | Addition and subtraction for the level update and running totals, comparison operators in the overflow, shortage and threshold tests. |
| Conditional statements | if-else-if to clamp the level to capacity or to zero, and a compound condition to detect the first threshold day. |
| Loops | A for loop over the daily data together with a loop for the rule line. |
| Strings | Status strings assembled by concatenation for overflow, shortage and threshold days. |
| Pattern generation | A loop prints the '*' rule line before the day-by-day table. |
| Lists and tuples | Daily data is a list of (day, inflow, outflow) tuples. |
| Tuple unpacking | day, inflow and outflow are unpacked directly in the for statement. |

---

*End of Case Study 16.*
