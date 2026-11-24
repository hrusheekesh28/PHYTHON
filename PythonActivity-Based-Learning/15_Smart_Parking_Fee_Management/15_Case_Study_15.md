# Case Study 15: Smart Parking Fee Management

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

A smart parking facility charges hourly, with different rates for two-wheelers, cars and SUVs. A part hour is charged as a full hour and any stay is charged for at least one hour. The facility also applies an overnight surcharge when a vehicle is parked across mid night, a daily cap on the charge for every 24-hour block, and a penalty for vehicles that stay beyond 24 hours. Bad data, such as a 25th hour in the day or an exit time earlier than the entry time, must be rejected instead of being charged.

The problem is to write a Python program that validates each parking record, computes the duration in whole hours, applies the category rate together with the overnight surcharge, the daily cap and the overstay penalty, and finally prints the fee for each vehicle along with the total collection for the day.

## 2. Objectives

The main objective is to design a Python program that processes parking entry and exit times, vehicle categories and tariffs to compute fees using only the topics covered in the assigned syllabus. The specific objectives are:

1. Validate entry and exit times before any money is calculated.
2. Compute the parking duration in hours, rounding any part hour up to a full hour.
3. Apply the hourly rate for the vehicle category, the overnight surcharge and a daily cap.
4. Apply an overstay penalty beyond 24 hours and produce an overall collection report.

**Syllabus topics exercised:** lists of tuples, unpacking, nested if-else, while loop with blocks, min/cap logic.

## 3. Assumptions

- Three vehicle categories are supported: Two-Wheeler Rs. 20/hour, Car Rs. 50/hour and SUV Rs. 70/hour.
- A part hour is charged as a full hour and the minimum chargeable duration is one hour.
- The maximum charge for any 24-hour block is Rs. 500.
- Parking is considered overnight when the exit day is later than the entry day, and an overnight surcharge of Rs. 100 applies.
- A penalty of Rs. 30 per hour applies to every hour of duration beyond 24 hours.
- Times are given as day number, hour (0 to 23) and minute (0 to 59). Any other value makes the record invalid.
- An exit time that is not later than the entry time makes the record invalid and no fee is charged.
- No lost-ticket fine, tax or card processing charge is modelled.

## 4. Algorithm

1. START.
2. Store the rate table as a list of tuples: (category, rate_per_hour).
3. Set DAILY_CAP = 500, OVERNIGHT_SURCHARGE = 100, PENALTY_AFTER_HOURS = 24, PENALTY_PER_HOUR = 30.
4. Store vehicle records as a list of tuples: (vehicle_no, category, entry_day, entry_hour, entry_min, exit_day, exit_hour, exit_min).
5. Repeat for each vehicle record:
    - Unpack the eight fields.
    - If any hour is outside 0 to 23 then mark the record invalid with the reason 'hour must be between 0 and 23'.
    - Else if any minute is outside 0 to 59 then mark it invalid with the minutes reason.
    - Else if the entry day is less than 1 or the exit day is earlier than the entry day then mark it invalid with the day reason.
    - Convert entry and exit to total minutes: (day - 1) * 1440 + hour * 60 + minute.
    - If the record is still valid and exit_total <= entry_total then mark it invalid with the exit-after-entry reason.
    - If the record is invalid then display the reason, state that no fee is calculated and continue to the next record.
    - Compute duration_minutes = exit_total - entry_total and duration_hours = duration_minutes // 60, adding 1 if there is a remainder, with a minimum of 1.
    - Find the rate: repeat over the rate table and store the rate whose category matches the record.
    - Set overnight = True if the exit day is later than the entry day.
    - Compute the fee by repeating over 24-hour blocks: each block is at most 24 hours, its charge is block hours * rate capped at DAILY_CAP, and it is added to the fee.
    - If overnight then add the overnight surcharge and display it.
    - If duration_hours > 24 then compute penalty = (duration_hours - 24) * 30, add it to the fee and display it.
    - Add the fee to the total collection and display duration, rate and total fee.
6. End of vehicle loop.
7. Display the number of valid records, the number of invalid records and the total collection.
8. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 15](flowchart.png)

*Figure 15.1: Flowchart for Smart Parking Fee Management*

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
    rates <- [('Two-Wheeler', 20), ('Car', 50), ('SUV', 70)]
    DAILY_CAP <- 500
    OVERNIGHT_SURCHARGE <- 100
    PENALTY_AFTER_HOURS <- 24
    PENALTY_PER_HOUR <- 30
    total_collection <- 0

    FOR EACH vehicle record DO
        vno, category, e_day, e_hour, e_min, x_day, x_hour, x_min <- record
        valid <- TRUE
        IF e_hour < 0 OR e_hour > 23 OR x_hour < 0 OR x_hour > 23 THEN
            DISPLAY 'INVALID: hour must be between 0 and 23'
            valid <- FALSE
        ELSE IF minutes out of range THEN
            DISPLAY 'INVALID: minutes must be between 0 and 59'
            valid <- FALSE
        ELSE IF e_day < 1 OR x_day < e_day THEN
            DISPLAY 'INVALID: exit day cannot be before entry day'
            valid <- FALSE
        END IF

        entry_total <- (e_day - 1) * 1440 + e_hour * 60 + e_min
        exit_total  <- (x_day - 1) * 1440 + x_hour * 60 + x_min

        IF valid AND exit_total <= entry_total THEN
            DISPLAY 'INVALID: exit time must be after entry time'
            valid <- FALSE
        END IF

        IF NOT valid THEN
            DISPLAY 'Fee not calculated'
            CONTINUE
        END IF

        minutes <- exit_total - entry_total
        hours <- minutes / 60
        IF minutes MOD 60 > 0 THEN hours <- hours + 1
        IF hours = 0 THEN hours <- 1

        rate <- 0
        FOR EACH (cat, r) IN rates DO
            IF cat = category THEN rate <- r
        END FOR

        fee <- 0
        remaining <- hours
        WHILE remaining > 0 DO
            block <- MIN(remaining, 24)
            block_fee <- block * rate
            IF block_fee > DAILY_CAP THEN block_fee <- DAILY_CAP
            fee <- fee + block_fee
            remaining <- remaining - block
        END WHILE

        IF x_day > e_day THEN
            fee <- fee + OVERNIGHT_SURCHARGE
            DISPLAY 'Overnight surcharge', OVERNIGHT_SURCHARGE
        END IF

        IF hours > PENALTY_AFTER_HOURS THEN
            penalty <- (hours - PENALTY_AFTER_HOURS) * PENALTY_PER_HOUR
            fee <- fee + penalty
            DISPLAY 'Penalty', penalty
        END IF

        total_collection <- total_collection + fee
        DISPLAY hours, rate, fee
    END FOR

    DISPLAY 'Total collection', total_collection
END
```

## 7. Python Source Code

File: [`15_parking_fee.py`](15_parking_fee.py)

```python
# ============================================================
# Case Study 15: Smart Parking Fee Management
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 15: SMART PARKING FEE MANAGEMENT")
print("=" * 65)

# Hourly rates: list of tuples (category, rate_per_hour)
rates = [
    ("Two-Wheeler", 20),
    ("Car", 50),
    ("SUV", 70),
]

DAILY_CAP = 500          # max fee per 24 hours
OVERNIGHT_SURCHARGE = 100  # if parking crosses midnight (00:00)
PENALTY_AFTER_HOURS = 24
PENALTY_PER_HOUR = 30

# Vehicle records: list of tuples
# (vehicle_no, category, entry_day, entry_hour, entry_min, exit_day, exit_hour, exit_min)
vehicles = [
    ("AP16 AB 1234", "Car", 1, 9, 0, 1, 12, 30),
    ("AP16 CD 5678", "Two-Wheeler", 1, 22, 0, 2, 2, 0),
    ("AP16 EF 9012", "SUV", 1, 8, 0, 3, 10, 0),
    ("AP16 GH 3456", "Car", 1, 10, 15, 1, 10, 45),
    ("AP16 IJ 7890", "Car", 1, 25, 0, 1, 12, 0),   # invalid hour -> reject
    ("AP16 KL 2345", "Two-Wheeler", 1, 9, 0, 1, 8, 0),  # exit before entry -> reject
]

# Pattern generation
for i in range(65):
    print("*", end="")
print()

total_collection = 0
valid_count = 0
invalid_count = 0

for record in vehicles:
    vehicle_no, category, e_day, e_hour, e_min, x_day, x_hour, x_min = record
    print("\nVehicle: " + vehicle_no + "  (" + category + ")")
    print("-" * 65)

    # ---- Validation of time inputs ----
    valid = True
    if e_hour < 0 or e_hour > 23 or x_hour < 0 or x_hour > 23:
        print("  INVALID: hour must be between 0 and 23.")
        valid = False
    elif e_min < 0 or e_min > 59 or x_min < 0 or x_min > 59:
        print("  INVALID: minutes must be between 0 and 59.")
        valid = False
    elif e_day < 1 or x_day < e_day:
        print("  INVALID: exit day cannot be before entry day.")
        valid = False

    # Convert to total minutes for duration calculation
    entry_total = (e_day - 1) * 1440 + e_hour * 60 + e_min
    exit_total = (x_day - 1) * 1440 + x_hour * 60 + x_min

    if valid and exit_total <= entry_total:
        print("  INVALID: exit time must be after entry time.")
        valid = False

    if not valid:
        invalid_count = invalid_count + 1
        print("  Fee: NOT CALCULATED (invalid record)")
        continue

    valid_count = valid_count + 1
    duration_minutes = exit_total - entry_total
    # Round up to next hour (minimum 1 hour)
    duration_hours = duration_minutes // 60
    if duration_minutes % 60 > 0:
        duration_hours = duration_hours + 1
    if duration_hours == 0:
        duration_hours = 1

    # Find rate for category (loop over rates list)
    rate = 0
    for cat, r in rates:   # unpacking
        if cat == category:
            rate = r

    # Overnight check: crosses midnight if exit day > entry day
    overnight = False
    if x_day > e_day:
        overnight = True

    # Fee calculation with daily cap
    # Split duration into 24-hour blocks for cap
    fee = 0
    remaining = duration_hours
    while remaining > 0:
        block = remaining
        if block > 24:
            block = 24
        block_fee = block * rate
        if block_fee > DAILY_CAP:
            block_fee = DAILY_CAP
        fee = fee + block_fee
        remaining = remaining - block

    if overnight:
        fee = fee + OVERNIGHT_SURCHARGE
        print("  Overnight parking: +Rs." + str(OVERNIGHT_SURCHARGE) + " surcharge")

    # Penalty for overstay beyond 24 hours
    penalty = 0
    if duration_hours > PENALTY_AFTER_HOURS:
        penalty = (duration_hours - PENALTY_AFTER_HOURS) * PENALTY_PER_HOUR
        fee = fee + penalty
        print("  Penalty (overstay): +Rs." + str(penalty))

    total_collection = total_collection + fee
    print("  Duration: " + str(duration_hours) + " hour(s)  Rate: Rs." + str(rate) + "/hr")
    print("  Total fee: Rs." + str(fee))

print("\n" + "-" * 65)
print("PARKING SUMMARY")
print("-" * 65)
print("Valid records   : " + str(valid_count))
print("Invalid records : " + str(invalid_count))
print("Total collection: Rs." + str(total_collection))
print("=" * 65)
print("  END OF CASE STUDY 15")
print("=" * 65)
```

## 8. Test Cases

Six vehicle records were processed: three normal cases of increasing complexity, one very short stay that checks the rounding-up rule, and two records containing bad data that must be rejected before any calculation.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | AP16 AB 1234 (Car, day 1 09:00 to 12:30) | 210 minutes = 3.5 hours | Part hour must be charged in full | 4 hours * Rs. 50 = Rs. 200, no surcharge | Rs. 200 | The rounding rule changes 3.5 hours to 4 hours; without it the fee would be undercharged. |
| 2 | AP16 CD 5678 (Two-Wheeler, day 1 22:00 to day 2 02:00) | 240 minutes = 4 hours, exit day later | Overnight parking | 4 * Rs. 20 = Rs. 80 plus Rs. 100 surcharge | Rs. 180 | Confirms that the overnight check uses the day change, not the clock hour. |
| 3 | AP16 EF 9012 (SUV, day 1 08:00 to day 3 10:00) | 3000 minutes = 50 hours | More than 24 hours | 3 blocks of 24, 24 and 2 hours capped at Rs. 500 each = Rs. 1780, plus Rs. 100 surcharge and (50 - 24) * 30 = Rs. 780 penalty | Rs. 2020 | Exercises the daily cap, the multi-block loop, the overnight surcharge and the overstay penalty together. |
| 4 | AP16 GH 3456 (Car, day 1 10:15 to 10:45) | 30 minutes | Minimum one hour applies | 1 hour * Rs. 50 = Rs. 50 | Rs. 50 | The minimum-duration rule prevents a zero-hour charge for a very short stay. |
| 5 | AP16 IJ 7890 (Car, entry hour 25) | Hour outside 0 to 23 | Invalid input | Rule not reached; fee not calculated | Rejected | Validation happens before arithmetic, so no nonsense duration is produced from an impossible time. |
| 6 | AP16 KL 2345 (Two-Wheeler, 09:00 to 08:00 same day) | Exit earlier than entry | exit_total <= entry_total | Fee not calculated | Rejected | A negative duration is impossible, so the record is rejected rather than charged. |

**Result:** all 6 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 15.2: Console output produced by running `python3 15_parking_fee.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 15: SMART PARKING FEE MANAGEMENT
=================================================================
*****************************************************************

Vehicle: AP16 AB 1234  (Car)
-----------------------------------------------------------------
  Duration: 4 hour(s)  Rate: Rs.50/hr
  Total fee: Rs.200

Vehicle: AP16 CD 5678  (Two-Wheeler)
-----------------------------------------------------------------
  Overnight parking: +Rs.100 surcharge
  Duration: 4 hour(s)  Rate: Rs.20/hr
  Total fee: Rs.180

Vehicle: AP16 EF 9012  (SUV)
-----------------------------------------------------------------
  Overnight parking: +Rs.100 surcharge
  Penalty (overstay): +Rs.780
  Duration: 50 hour(s)  Rate: Rs.70/hr
  Total fee: Rs.2020

Vehicle: AP16 GH 3456  (Car)
-----------------------------------------------------------------
  Duration: 1 hour(s)  Rate: Rs.50/hr
  Total fee: Rs.50

Vehicle: AP16 IJ 7890  (Car)
-----------------------------------------------------------------
  INVALID: hour must be between 0 and 23.
  Fee: NOT CALCULATED (invalid record)

Vehicle: AP16 KL 2345  (Two-Wheeler)
-----------------------------------------------------------------
  INVALID: exit time must be after entry time.
  Fee: NOT CALCULATED (invalid record)

-----------------------------------------------------------------
PARKING SUMMARY
-----------------------------------------------------------------
Valid records   : 4
Invalid records : 2
Total collection: Rs.2450
=================================================================
  END OF CASE STUDY 15
=================================================================
```

## 10. Conclusion

The case study demonstrates that a fee engine is mostly a validation engine. Two of the six records were rejected before any arithmetic was performed, which prevents negative durations and impossible clock times from becoming money.

Four independent pricing rules were combined: the category rate, the rounding up of part hours, the overnight surcharge and the daily cap with the overstay penalty. Each rule is implemented as a separate step, so each can be tested on its own.

The 24-hour block loop made the cap behave correctly for long stays: the 50-hour SUV stayed for three chargeable blocks and was capped once per block rather than once for the whole period.

The results were verified by hand for every record. For example the SUV total of Rs. 2020 equals the two full capped blocks, one two-hour block, the Rs. 100 overnight surcharge and the Rs. 780 penalty.

Working in total minutes since day 1 is a simple technique that avoids all date arithmetic, and it is fully achievable with the syllabus operators only.

One limitation is that the rates are hard-coded in a list at the top of the program. Because the lookup is already a separate loop, changing the tariff means changing one line of data only.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Separating validation from computation and modelling money as a sequence of independent rule applications. |
| Variables and data types | Integers for hours, minutes and rupees; strings for vehicle numbers and categories; a flag for overnight and for validity. |
| Operators | Multiplication and integer division for duration, modulus to test part hours, addition for fee accumulation. |
| Conditional statements | Four nested validation tests followed by separate conditionals for the surcharge and the penalty. |
| Loops | A for loop over vehicles, a loop for the rate lookup and a while loop for the 24-hour charging blocks. |
| Strings | Category comparison during rate lookup and concatenated fee messages. |
| Pattern generation | Loop-generated '*' rule lines and '-' separators for each vehicle block. |
| Lists and tuples | The rate table and the vehicle records are both lists of tuples. |
| Tuple unpacking | Vehicle records with eight fields are unpacked in a single statement, and rate tuples are unpacked in the lookup loop. |

---

*End of Case Study 15.*
