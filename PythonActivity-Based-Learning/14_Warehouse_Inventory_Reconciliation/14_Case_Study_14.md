# Case Study 14: Warehouse Inventory Reconciliation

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

A warehouse keeps a book figure of stock for every product. During stock-taking, a physical count is made and then compared with the book figure. Mismatches must be investigated as shortages or excesses, and products whose stock has fallen below a reorder level must be replenished.

The problem is to write a Python program that, for each product, computes the expected closing stock as opening stock plus incoming quantity minus dispatched quantity, compares it with the physical closing stock, classifies the difference as OK, SHORTAGE or EXCESS, finds those products whose expected stock is below the reorder level, and calculates how many units must be ordered. The program must also print warehouse-level totals and a consolidated replenishment list.

## 2. Objectives

The main objective is to design a Python program that processes opening stock, inward, outward and physical stock figures to reconcile inventory using only the topics covered in the assigned syllabus. The specific objectives are:

1. Recompute the expected closing stock of every product from opening stock, incoming quantity and dispatched quantity.
2. Compare the expected closing stock with the physical closing stock and classify the difference.
3. Detect shortages and excesses and total them for the whole warehouse.
4. Determine which products fall below their reorder level and how many units must be ordered.

**Syllabus topics exercised:** lists of tuples, unpacking, if-elif-else, string padding with loops, counters.

## 3. Assumptions

- Expected closing stock = opening stock + incoming quantity - dispatched quantity.
- Discrepancy = physical closing stock - expected closing stock.
- A negative discrepancy is a shortage, a positive discrepancy is an excess, and zero is OK.
- Replenishment is based on the expected closing stock, not on the physical count, because ordering decisions use the book figure.
- Required order quantity = reorder level - expected closing stock.
- One physical count per product is available; no unit conversion or wastage percentage is modelled.
- All quantities are whole numbers in the same unit for each product.

## 4. Algorithm

1. START.
2. Store product data as a list of tuples: (product, opening, incoming, dispatched, physical, reorder_level).
3. Set shortage_count = 0, excess_count = 0, ok_count = 0, total_discrepancy = 0 and create an empty replenishment list.
4. Build the column heading row with while loops that append spaces to each column string so that the columns line up.
5. Repeat for each product tuple:
    - Unpack the six fields.
    - Compute expected = opening + incoming - dispatched.
    - Compute discrepancy = physical - expected.
    - If discrepancy = 0 then status = 'OK' and ok_count = ok_count + 1.
    - Else if discrepancy < 0 then status = 'SHORTAGE' and shortage_count = shortage_count + 1.
    - Else status = 'EXCESS' and excess_count = excess_count + 1.
    - Add discrepancy to total_discrepancy.
    - Build the row string by appending spaces with while loops after each field, then display the product, expected, physical, discrepancy and status.
    - If expected < reorder_level then compute needed = reorder_level - expected, add (product, needed) to the replenishment list and display the reorder note.
6. End of product loop.
7. Display the number of products checked, the OK, shortage and excess counts, the net discrepancy and the number of items needing reorder.
8. Display each entry of the replenishment list.
9. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 14](flowchart.png)

*Figure 14.1: Flowchart for Warehouse Inventory Reconciliation*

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
    products <- [(product, opening, incoming, dispatched, physical, reorder), ...]
    shortage_count <- 0
    excess_count <- 0
    ok_count <- 0
    total_discrepancy <- 0
    replenish_list <- []

    DISPLAY headings
    FOR EACH product IN products DO
        name, opening, incoming, dispatched, physical, reorder <- product
        expected <- opening + incoming - dispatched
        discrepancy <- physical - expected

        IF discrepancy = 0 THEN
            status <- 'OK'
            ok_count <- ok_count + 1
        ELSE IF discrepancy < 0 THEN
            status <- 'SHORTAGE'
            shortage_count <- shortage_count + 1
        ELSE
            status <- 'EXCESS'
            excess_count <- excess_count + 1
        END IF

        total_discrepancy <- total_discrepancy + discrepancy
        DISPLAY name, expected, physical, discrepancy, status

        IF expected < reorder THEN
            needed <- reorder - expected
            APPEND (name, needed) TO replenish_list
            DISPLAY 'REORDER', needed, 'units'
        END IF
    END FOR

    DISPLAY ok_count, shortage_count, excess_count, total_discrepancy
    FOR EACH (name, needed) IN replenish_list DO
        DISPLAY name, needed
    END FOR
END
```

## 7. Python Source Code

File: [`14_inventory_reconciliation.py`](14_inventory_reconciliation.py)

```python
# ============================================================
# Case Study 14: Warehouse Inventory Reconciliation
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, nested lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 14: WAREHOUSE INVENTORY RECONCILIATION")
print("=" * 65)

# Product data: list of tuples
# (product, opening_stock, incoming, dispatched, physical_closing, reorder_level)
products = [
    ("Laptop", 50, 20, 30, 40, 30),
    ("Mouse", 200, 100, 120, 175, 100),
    ("Keyboard", 80, 0, 50, 30, 40),
    ("Monitor", 25, 15, 10, 30, 20),
    ("Printer", 15, 5, 18, 2, 10),
    ("Headphones", 100, 50, 40, 115, 60),
]

# Pattern generation
for i in range(65):
    print("*", end="")
print()

total_discrepancy = 0
shortage_count = 0
excess_count = 0
ok_count = 0
replenish_items = []

# Build the heading row by padding each column with a while loop (strings + loops)
heading = ""
column = "Product"
while len(column) < 16:
    column = column + " "
heading = heading + column
column = "Expected"
while len(column) < 10:
    column = column + " "
heading = heading + column
column = "Physical"
while len(column) < 10:
    column = column + " "
heading = heading + column
column = "Discrepancy"
while len(column) < 13:
    column = column + " "
heading = heading + column + "Status"
print(heading)
print("-" * 65)

for product, opening, incoming, dispatched, physical, reorder in products:
    expected = opening + incoming - dispatched
    discrepancy = physical - expected

    # Classify discrepancy
    if discrepancy == 0:
        status = "OK"
        ok_count = ok_count + 1
    elif discrepancy < 0:
        status = "SHORTAGE"
        shortage_count = shortage_count + 1
    else:
        status = "EXCESS"
        excess_count = excess_count + 1

    total_discrepancy = total_discrepancy + discrepancy

    # Build one aligned table row using a while loop for every column
    row = product
    while len(row) < 16:
        row = row + " "
    row = row + str(expected)
    while len(row) < 26:
        row = row + " "
    row = row + str(physical)
    while len(row) < 36:
        row = row + " "
    row = row + str(discrepancy)
    while len(row) < 49:
        row = row + " "
    row = row + status
    print(row)

    # Replenishment: based on expected stock vs reorder level
    if expected < reorder:
        needed = reorder - expected
        replenish_items.append((product, needed))
        print("  -> REORDER: expected " + str(expected) + " < reorder level " +
              str(reorder) + ". Order " + str(needed) + " more units.")

print("\n" + "-" * 65)
print("RECONCILIATION SUMMARY")
print("-" * 65)
print("Products checked      : " + str(len(products)))
print("OK                    : " + str(ok_count))
print("Shortage              : " + str(shortage_count))
print("Excess                : " + str(excess_count))
print("Net discrepancy       : " + str(total_discrepancy) + " units")
print("Items needing reorder : " + str(len(replenish_items)))

if len(replenish_items) > 0:
    print("\nReplenishment list:")
    for item, qty in replenish_items:   # unpacking
        print("  - " + item + ": order " + str(qty) + " units")

print("\n" + "=" * 65)
print("  END OF CASE STUDY 14")
print("=" * 65)
```

## 8. Test Cases

Six products were reconciled. The data set includes an exact match, a shortage, an excess, and two products that are accurate but still below their reorder level, so the distinction between 'record is wrong' and 'stock is low' is tested explicitly.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Laptop | 50 + 20 - 30 = 40, physical 40 | Discrepancy 0 | OK, no reorder (40 > 30) | OK | Baseline exact match; expected stock is above the reorder level so no action is taken. |
| 2 | Mouse | 200 + 100 - 120 = 180, physical 175 | Discrepancy -5 | SHORTAGE | Shortage | The physical count is lower than the books, which in practice means loss, damage or unrecorded dispatch. |
| 3 | Headphones | 100 + 50 - 40 = 110, physical 115 | Discrepancy +5 | EXCESS | Excess | More stock is present than the books show; typical causes are unrecorded returns or a dispatch entry error. |
| 4 | Keyboard | 80 + 0 - 50 = 30, physical 30 | Discrepancy 0 but 30 < reorder level 40 | OK plus REORDER 10 units | OK with reorder | This is the key case: the records are correct yet the stock is low, so replenishment is still required. |
| 5 | Printer | 15 + 5 - 18 = 2, physical 2 | Discrepancy 0 but 2 < reorder level 10 | OK plus REORDER 8 units | OK with reorder | Second instance of the same principle, with a much larger replenishment quantity. |
| 6 | Warehouse totals | Net discrepancy across six products | Sum of +5 and -5 plus zeroes | Net discrepancy 0 but 1 shortage and 1 excess | Totals do not cancel the problem | Important lesson: a net figure of zero hides two offsetting errors, so counts by category are reported as well. |

**Result:** all 6 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 14.2: Console output produced by running `python3 14_inventory_reconciliation.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 14: WAREHOUSE INVENTORY RECONCILIATION
=================================================================
*****************************************************************
Product         Expected  Physical  Discrepancy  Status
-----------------------------------------------------------------
Laptop          40        40        0            OK
Mouse           180       175       -5           SHORTAGE
Keyboard        30        30        0            OK
  -> REORDER: expected 30 < reorder level 40. Order 10 more units.
Monitor         30        30        0            OK
Printer         2         2         0            OK
  -> REORDER: expected 2 < reorder level 10. Order 8 more units.
Headphones      110       115       5            EXCESS

-----------------------------------------------------------------
RECONCILIATION SUMMARY
-----------------------------------------------------------------
Products checked      : 6
OK                    : 4
Shortage              : 1
Excess                : 1
Net discrepancy       : 0 units
Items needing reorder : 2

Replenishment list:
  - Keyboard: order 10 units
  - Printer: order 8 units

=================================================================
  END OF CASE STUDY 14
=================================================================
```

## 10. Conclusion

The case study separates three different ideas that are easy to confuse: expected stock (a calculation), discrepancy (a comparison) and replenishment (a decision). Each is computed with a separate step, which keeps the program readable and auditable.

The classification of discrepancies using a three-way if-else structure produced correct counts of one shortage and one excess, and the padded output made the reconciliation table easy to read on screen.

The most valuable finding is that the net discrepancy is zero while a shortage and an excess of five units each exist. This proves that offsetting errors can hide inside a single total, so per-category reporting is essential in a real stock-taking process.

Replenishment was correctly based on expected stock rather than on the physical count, and two products with perfect records still needed reordering because their stock had fallen below the reorder level.

The program uses only lists, tuples, unpacking, conditionals, loops and string operations. The column alignment is produced entirely by while loops that concatenate spaces, which shows that neatly formatted output needs no external library and no function of any kind.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Separating calculation, comparison and decision into three independent passes over the data. |
| Variables and data types | Integer quantities, string status labels and counters for each classification. |
| Operators | Addition and subtraction for expected stock, subtraction for discrepancy, comparison operators for the three-way test. |
| Conditional statements | A three-way if-else-if for OK / SHORTAGE / EXCESS and a separate if for the reorder decision. |
| Loops | A for loop over products, while loops that pad each column of the table, and a loop to print the replenishment list. |
| Strings | Columns are aligned by appending spaces to a string with while loops, then printing the built row. |
| Pattern generation | A loop-generated '*' rule line and fixed '-' column separators. |
| Lists and tuples | Product data is a list of tuples with six fields; the replenishment list is a list of (name, quantity) tuples. |
| Tuple unpacking | Six-field records are unpacked in the loop header, including in the final replenishment loop. |

---

*End of Case Study 14.*
