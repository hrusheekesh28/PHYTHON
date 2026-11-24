# Python Activity-Based Learning

**Ten complete Python case studies (Case Study 11 to Case Study 20) developed strictly within the assigned programming syllabus.**

Each case study is a self-contained deliverable containing the problem statement, objectives, assumptions, algorithm, flowchart, pseudocode, Python source code, test cases, output screenshots and conclusion.

---

## Syllabus Scope

Every program in this repository uses **only** the following topics:

Computational Thinking · Algorithms · Flowcharts · Pseudocode · Variables · Data Types · Operators · Conditional Statements · Loops · Strings · Pattern Generation · Lists · Nested Lists · Tuples · Tuple Operations · Unpacking

No functions, dictionaries, classes, modules, file handling or external libraries are used in any solution. All input data is stored inside the program in lists and tuples, so every program runs as-is with `python3 filename.py` and needs no typing during a viva.

---

## Case Studies

| # | Case Study | Core Idea | Files |
|---|---|---|---|
| 11 | Examination Result and Grace-Mark Validation | Subject-wise pass criteria, two-level grace-mark limits, classification | [Folder](11_Examination_Result_Grace_Mark_Validation) · [Report](11_Examination_Result_Grace_Mark_Validation/11_Case_Study_11.md) · [Code](11_Examination_Result_Grace_Mark_Validation/11_examination_result.py) |
| 12 | Attendance Recovery Computation | Eligibility at 75%, minimum consecutive classes to recover, future scenarios | [Folder](12_Attendance_Recovery_Computation) · [Report](12_Attendance_Recovery_Computation/12_Case_Study_12.md) · [Code](12_Attendance_Recovery_Computation/12_attendance_recovery.py) |
| 13 | ATM Transaction Sequence Simulation | Deposits and withdrawals, per-transaction and daily limits, summary | [Folder](13_ATM_Transaction_Simulation) · [Report](13_ATM_Transaction_Simulation/13_Case_Study_13.md) · [Code](13_ATM_Transaction_Simulation/13_atm_simulation.py) |
| 14 | Warehouse Inventory Reconciliation | Expected versus physical stock, shortage and excess, replenishment | [Folder](14_Warehouse_Inventory_Reconciliation) · [Report](14_Warehouse_Inventory_Reconciliation/14_Case_Study_14.md) · [Code](14_Warehouse_Inventory_Reconciliation/14_inventory_reconciliation.py) |
| 15 | Smart Parking Fee Management | Time validation, category rates, overnight surcharge, daily cap, penalty | [Folder](15_Smart_Parking_Fee_Management) · [Report](15_Smart_Parking_Fee_Management/15_Case_Study_15.md) · [Code](15_Smart_Parking_Fee_Management/15_parking_fee.py) |
| 16 | Multi-Day Water Tank Simulation | Inflow and outflow, overflow and shortage, first threshold day | [Folder](16_Multi_Day_Water_Tank_Simulation) · [Report](16_Multi_Day_Water_Tank_Simulation/16_Case_Study_16.md) · [Code](16_Multi_Day_Water_Tank_Simulation/16_water_tank.py) |
| 17 | Student Performance Trend Analysis | Improvement and decline, consistently weak subjects, classification | [Folder](17_Student_Performance_Trend_Analysis) · [Report](17_Student_Performance_Trend_Analysis/17_Case_Study_17.md) · [Code](17_Student_Performance_Trend_Analysis/17_performance_trend.py) |
| 18 | Fuel Consumption and Route Comparison | Fuel requirement, protected reserve, feasibility, lowest-cost option | [Folder](18_Fuel_Consumption_Route_Comparison) · [Report](18_Fuel_Consumption_Route_Comparison/18_Case_Study_18.md) · [Code](18_Fuel_Consumption_Route_Comparison/18_fuel_comparison.py) |
| 19 | Multi-Product Shopping Budget Constraint | Discount rules, fixed budget, greedy quantity reduction | [Folder](19_Shopping_Budget_Constraint) · [Report](19_Shopping_Budget_Constraint/19_Case_Study_19.md) · [Code](19_Shopping_Budget_Constraint/19_shopping_budget.py) |
| 20 | University Admission Decision Engine | Eligibility filters, tie-breaking, manual ranking, seat allocation | [Folder](20_University_Admission_Decision_Engine) · [Report](20_University_Admission_Decision_Engine/20_Case_Study_20.md) · [Code](20_University_Admission_Decision_Engine/20_admission_engine.py) |

---

## Repository Structure

```
PythonActivity-Based-Learning/
│
├── README.md
├── 11_Examination_Result_Grace_Mark_Validation/
│   ├── 11_Case_Study_11.md        <- full report (all 10 deliverables)
│   ├── 11_examination_result.py   <- Python source code
│   ├── flowchart.png              <- flowchart diagram
│   ├── output.png                 <- output screenshot
│   └── output.txt                 <- plain-text copy of the output
├── 12_Attendance_Recovery_Computation/
│   └── ... same five files
├── ...
└── 20_University_Admission_Decision_Engine/
    └── ... same five files
```

Every case-study folder contains exactly five files, so the submission is uniform and easy to verify.

---

## Deliverables Checklist

Each of the ten case studies contains all ten mandatory deliverables:

| # | Deliverable | Where to Find It |
|---|---|---|
| 1 | Problem Statement | Section 1 of the report |
| 2 | Objectives | Section 2 of the report |
| 3 | Assumptions | Section 3 of the report |
| 4 | Algorithm | Section 4 of the report, numbered steps with nesting |
| 5 | Flowchart | Section 5 of the report and `flowchart.png` |
| 6 | Pseudocode | Section 6 of the report in BEGIN ... END form |
| 7 | Python Source Code | Section 7 of the report and the `.py` file |
| 8 | Test Cases | Section 8 of the report, six to eight cases per study |
| 9 | Output Screenshots | Section 9 of the report and `output.png`, plus `output.txt` |
| 10 | Conclusion | Section 10 of the report, plus a syllabus coverage table |

---

## How to Run Any Program

```bash
# 1. install Python 3 (3.8 or newer) - no extra packages required
python3 --version

# 2. run a case study directly
cd 13_ATM_Transaction_Simulation
python3 13_atm_simulation.py
```

The programs contain their own demo data, so they run without any input. To test your own data during a viva, edit the list of tuples near the top of the program (for example the `transactions`, `students` or `vehicles` list) and run it again.

---

## Viewing the Flowcharts and Output Screenshots

* The `.md` reports embed the images, so opening a report on GitHub shows the flowchart and the output screenshot inline.
* To view an image by itself, open `flowchart.png` or `output.png` inside any case-study folder.
* `output.txt` holds the same console text as `output.png`, which is useful for copying results into a record book.

---

## Output Screenshots - Important Note

The images in `output.png` were generated by rendering the **actual console output** of each program in a terminal-style frame. The text inside the image is byte-for-byte the output that `python3` produced on execution. If your college requires a screenshot of your own machine's terminal window, run the program and press `PrtScr` (or use the Snipping Tool) to capture it, then replace `output.png` with your own capture. The `output.txt` file can be used to confirm that the visible text matches.

---

## Suggested Study Order

| Order | Case Study | Why This Order |
|---|---|---|
| 1 | 11 Examination Result | Simplest nested-list traversal plus a two-level condition |
| 2 | 14 Warehouse Inventory | Straight-line arithmetic with a three-way classification |
| 3 | 16 Water Tank | Adds clamping and a first-occurrence flag |
| 4 | 12 Attendance Recovery | Introduces while loops as a search instead of algebra |
| 5 | 13 ATM Simulation | Introduces state changes and ordered validation |
| 6 | 15 Parking Fee | Combines validation, tiers, caps and penalties |
| 7 | 18 Fuel Comparison | Adds a feasibility filter before an optimisation |
| 8 | 19 Shopping Budget | Adds a greedy reduction loop with recomputation |
| 9 | 17 Performance Trend | Deepest nested structure: student, subject, scores |
| 10 | 20 Admission Engine | Only study with manual sorting, so it comes last |

---

## Academic Integrity Note

These programs were written for the assigned syllabus and every calculation can be traced by hand from the printed output. The test cases in each report include the arithmetic verification so that the logic can be defended in a viva rather than only demonstrated.

---

## Author

**Name:** ______________________
**Roll Number:** ______________________
**Class / Section:** ______________________
**Department:** Computer Science
**Subject:** Python Programming (Activity-Based Learning)
**Academic Year:** 2025 - 2026
