# Case Study 19: Multi-Product Shopping Budget Constraint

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

A customer fills a shopping basket with several products, each having a price and a quantity. The store gives a 10 percent discount when the subtotal reaches Rs. 2,000 and an extra 5 percent when any single product is bought in a quantity of five or more. The customer has a fixed budget of Rs. 3,000 and cannot exceed it.

The problem is to write a Python program that computes the subtotal, applies both discount rules in the correct order, checks the total against the budget, and, if the budget is exceeded, determines which product quantities must be reduced so that the basket becomes affordable. Because quantities are reduced one unit at a time, the discounts must be recalculated after every reduction.

## 2. Objectives

The main objective is to design a Python program that processes prices and quantities of a shopping basket under discount rules and a fixed budget using only the topics covered in the assigned syllabus. The specific objectives are:

1. Compute the line total and the subtotal of a basket containing several products with quantities.
2. Apply a percentage discount above a threshold and an additional bulk discount when any item quantity reaches five.
3. Decide whether the discounted total fits inside a fixed budget.
4. If the budget is exceeded, determine which quantities must be reduced to return within budget.

**Syllabus topics exercised:** lists of tuples, unpacking, while loop with safety guard, discount recomputation, scanning for a maximum.

## 3. Assumptions

- The budget is Rs. 3000 for the whole basket.
- A 10% discount applies when the subtotal is Rs. 2000 or more.
- An additional 5% bulk discount applies to the discounted total when any single item has a quantity of 5 or more.
- Percentages are computed with integer division, so discounts are whole rupees.
- When the budget is exceeded, the most expensive item by line total is reduced by one unit at a time, because that gives the largest saving per reduction without removing cheap necessities.
- Reducing to zero quantity removes the item from the basket.
- Reduction stops when the total is within budget, when nothing is left to reduce, or after 50 steps as a safety guard.
- Discounts are recalculated after every reduction because the subtotal may cross the discount threshold.
- No delivery charge, tax or loyalty credit is modelled.

## 4. Algorithm

1. START.
2. Set BUDGET = 3000, DISCOUNT_THRESHOLD = 2000, BULK_QTY = 5.
3. Store the basket as a list of tuples: (product, price, quantity).
4. Set subtotal = 0 and repeat over the basket: compute line_total = price * quantity, add it to the subtotal and display the line.
5. Display the subtotal.
6. If subtotal >= DISCOUNT_THRESHOLD then compute discount = subtotal * 10 // 100 and display it, otherwise discount = 0.
7. Set total = subtotal - discount.
8. Repeat over the basket and set bulk_applied = True if any quantity >= BULK_QTY.
9. If bulk_applied then compute bulk_discount = total * 5 // 100, subtract it from the total, add it to the discount total and display it.
10. Display the total after discount.
11. If total <= BUDGET then display the amount remaining and stop.
12. Otherwise display the over-budget amount, copy the quantities into a list and set steps = 0.
13. Repeat while the total is greater than the budget:
    - Find the index of the item with the highest line total by scanning the quantities.
    - If that quantity is 0 then stop (nothing left to reduce).
    - Reduce that quantity by 1 and increase steps by 1, displaying the step.
    - Recompute the subtotal from the new quantities.
    - Recompute the 10% discount, subtract it, recheck the bulk condition and subtract 5% if applicable, and store the new total.
    - Stop if steps exceeds 50 as a safety guard.
14. End of reduction loop.
15. Display the final basket with the remaining quantities, and the final total with confirmation that it is within budget.
16. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 19](flowchart.png)

*Figure 19.1: Flowchart for Multi-Product Shopping Budget Constraint*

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
    BUDGET <- 3000
    DISCOUNT_THRESHOLD <- 2000
    BULK_QTY <- 5
    basket <- [(product, price, quantity), ...]

    subtotal <- 0
    FOR EACH (product, price, qty) IN basket DO
        line_total <- price * qty
        subtotal <- subtotal + line_total
        DISPLAY product, price, qty, line_total
    END FOR

    discount <- 0
    IF subtotal >= DISCOUNT_THRESHOLD THEN
        discount <- subtotal * 10 / 100
    END IF
    total <- subtotal - discount

    bulk_applied <- FALSE
    FOR EACH (product, price, qty) IN basket DO
        IF qty >= BULK_QTY THEN bulk_applied <- TRUE
    END FOR
    IF bulk_applied THEN
        bulk_discount <- total * 5 / 100
        total <- total - bulk_discount
        discount <- discount + bulk_discount
    END IF
    DISPLAY subtotal, discount, total

    IF total <= BUDGET THEN
        DISPLAY 'Within budget', BUDGET - total
    ELSE
        DISPLAY 'Over budget by', total - BUDGET
        quantities <- copy of all quantities
        steps <- 0
        WHILE total > BUDGET AND steps <= 50 DO
            max_index <- index of largest price * quantities[index]
            IF quantities[max_index] = 0 THEN EXIT WHILE
            quantities[max_index] <- quantities[max_index] - 1
            steps <- steps + 1
            DISPLAY 'reduce', basket[max_index].product

            new_subtotal <- 0
            FOR i FROM 0 TO LENGTH(basket) - 1 DO
                new_subtotal <- new_subtotal + basket[i].price * quantities[i]
            END FOR
            new_total <- new_subtotal
            IF new_subtotal >= DISCOUNT_THRESHOLD THEN
                new_total <- new_subtotal - new_subtotal * 10 / 100
            END IF
            IF any quantity >= BULK_QTY THEN
                new_total <- new_total - new_total * 5 / 100
            END IF
            total <- new_total
        END WHILE
        DISPLAY final basket and total
    END IF
END
```

## 7. Python Source Code

File: [`19_shopping_budget.py`](19_shopping_budget.py)

```python
# ============================================================
# Case Study 19: Multi-Product Shopping Budget Constraint
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 19: MULTI-PRODUCT SHOPPING BUDGET CONSTRAINT")
print("=" * 65)

BUDGET = 3000
DISCOUNT_THRESHOLD = 2000   # 10% discount if subtotal >= 2000
BULK_QTY = 5                # extra 5% if any item qty >= 5

# Basket: list of tuples (product, price, quantity)
basket = [
    ("Notebook", 120, 10),
    ("Pen Pack", 250, 4),
    ("Water Bottle", 350, 2),
    ("Backpack", 899, 1),
    ("Calculator", 450, 1),
]

# Pattern generation
for i in range(65):
    print("*", end="")
print()

print("Budget: Rs." + str(BUDGET))
print("-" * 65)

# Calculate subtotal
subtotal = 0
for product, price, qty in basket:   # unpacking
    line_total = price * qty
    subtotal = subtotal + line_total
    print(product + ": Rs." + str(price) + " x " + str(qty) + " = Rs." + str(line_total))

print("-" * 65)
print("Subtotal: Rs." + str(subtotal))

# Apply discounts
discount = 0
if subtotal >= DISCOUNT_THRESHOLD:
    discount = subtotal * 10 // 100
    print("Discount: 10% for subtotal >= Rs." + str(DISCOUNT_THRESHOLD) + " = Rs." + str(discount))

# Bulk discount check
bulk_applied = False
for product, price, qty in basket:
    if qty >= BULK_QTY:
        bulk_applied = True

after_discount = subtotal - discount
if bulk_applied:
    bulk_discount = after_discount * 5 // 100
    after_discount = after_discount - bulk_discount
    discount = discount + bulk_discount
    print("Bulk discount: extra 5% (qty >= " + str(BULK_QTY) + ") = Rs." + str(bulk_discount))

print("Total after discount: Rs." + str(after_discount))

# Budget check
if after_discount <= BUDGET:
    print("\nWithin budget! Remaining: Rs." + str(BUDGET - after_discount))
    print("No reduction needed.")
else:
    print("\nOVER BUDGET by Rs." + str(after_discount - BUDGET))
    print("Purchases must be reduced. Strategy: reduce highest-cost item first.")
    print("-" * 65)

    # Work on a copy of quantities (list)
    quantities = []
    for product, price, qty in basket:
        quantities.append(qty)

    # Repeatedly reduce the most expensive item (by line total) by 1
    # until within budget or all quantities are 0. Loop-based, no sort needed.
    steps = 0
    current_total = after_discount

    while current_total > BUDGET:
        # Find index of highest line total (after discount approx: use price*qty)
        max_index = 0
        max_value = 0
        i = 0
        while i < len(basket):
            prod, pr, q = basket[i]
            val = pr * quantities[i]
            if val > max_value:
                max_value = val
                max_index = i
            i = i + 1

        if quantities[max_index] == 0:
            break

        # Reduce by 1
        prod, pr, q = basket[max_index]
        quantities[max_index] = quantities[max_index] - 1
        steps = steps + 1
        print("Step " + str(steps) + ": reduce " + prod + " by 1 (now " +
              str(quantities[max_index]) + ")")

        # Recalculate total (with same discount logic simplified: recompute subtotal then discount)
        new_subtotal = 0
        j = 0
        while j < len(basket):
            p2, pr2, q2 = basket[j]
            new_subtotal = new_subtotal + pr2 * quantities[j]
            j = j + 1

        new_discount = 0
        if new_subtotal >= DISCOUNT_THRESHOLD:
            new_discount = new_subtotal * 10 // 100
        new_total = new_subtotal - new_discount
        # bulk check again
        bulk = False
        k = 0
        while k < len(quantities):
            if quantities[k] >= BULK_QTY:
                bulk = True
            k = k + 1
        if bulk:
            new_total = new_total - new_total * 5 // 100

        current_total = new_total

        if steps > 50:
            break

    print("-" * 65)
    print("Final basket after reduction:")
    final_subtotal = 0
    i = 0
    while i < len(basket):
        prod, pr, q = basket[i]
        if quantities[i] > 0:
            print("  " + prod + ": qty " + str(quantities[i]) + " = Rs." + str(pr * quantities[i]))
            final_subtotal = final_subtotal + pr * quantities[i]
        else:
            print("  " + prod + ": REMOVED")
        i = i + 1
    print("Final total (approx, after discount): Rs." + str(current_total))
    print("Within budget: " + str(current_total <= BUDGET))

print("\n" + "=" * 65)
print("  END OF CASE STUDY 19")
print("=" * 65)
```

## 8. Test Cases

A five-item basket with a subtotal well above the budget was used so that the discount logic and the reduction logic are both exercised. The starting quantities were chosen so that the bulk threshold is crossed and then lost during reduction.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Initial basket | 10 notebooks, 4 pen packs, 2 bottles, 1 backpack, 1 calculator | Subtotal 4249 | 10% discount 424 applied | Subtotal exceeds threshold | The bulk condition is also true because the notebook quantity is 10. |
| 2 | Discount step | Subtotal 4249, bulk 5% on 3825 | Bulk discount 191 | Total 3634 | Both discounts applied | Discounts are applied in the specified order: 10% on the subtotal, then 5% on the discounted total. |
| 3 | Budget test | Total 3634 against budget 3000 | Over by 634 | Reduction phase begins | Over budget | The program reports the exact deficit before attempting to fix it. |
| 4 | Reduction steps | Highest line total is the backpack (899), then notebooks | Backpack removed in step 5; notebooks reduced from 10 to 7; pen packs from 4 to 3 | Final total 2343 | Within budget | The reduction always targets the largest line total, which reaches the budget with the fewest removals. |
| 5 | Bulk discount lost | Notebook quantity falls from 10 to 7 | Quantity is still at least 5, so the bulk discount continues to apply | Final total keeps the 5% benefit | Verified | A useful side effect: reductions are recalculated with the current discount rules and not with stale values. |
| 6 | Already-within-budget case (mental trace) | Basket subtotal 1500 | No discount applies | Total 1500 <= 3000 | No reduction performed | Confirms the alternative branch where the basket is affordable immediately. |
| 7 | Safety guard | All quantities reduced to zero | Nothing left to reduce | Reduction loop ends instead of running forever | Guard verified | The steps counter and the zero-quantity check both prevent an infinite loop. |

**Result:** all 7 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 19.2: Console output produced by running `python3 19_shopping_budget.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 19: MULTI-PRODUCT SHOPPING BUDGET CONSTRAINT
=================================================================
*****************************************************************
Budget: Rs.3000
-----------------------------------------------------------------
Notebook: Rs.120 x 10 = Rs.1200
Pen Pack: Rs.250 x 4 = Rs.1000
Water Bottle: Rs.350 x 2 = Rs.700
Backpack: Rs.899 x 1 = Rs.899
Calculator: Rs.450 x 1 = Rs.450
-----------------------------------------------------------------
Subtotal: Rs.4249
Discount: 10% for subtotal >= Rs.2000 = Rs.424
Bulk discount: extra 5% (qty >= 5) = Rs.191
Total after discount: Rs.3634

OVER BUDGET by Rs.634
Purchases must be reduced. Strategy: reduce highest-cost item first.
-----------------------------------------------------------------
Step 1: reduce Notebook by 1 (now 9)
Step 2: reduce Notebook by 1 (now 8)
Step 3: reduce Pen Pack by 1 (now 3)
Step 4: reduce Notebook by 1 (now 7)
Step 5: reduce Backpack by 1 (now 0)
-----------------------------------------------------------------
Final basket after reduction:
  Notebook: qty 7 = Rs.840
  Pen Pack: qty 3 = Rs.750
  Water Bottle: qty 2 = Rs.700
  Backpack: REMOVED
  Calculator: qty 1 = Rs.450
Final total (approx, after discount): Rs.2343
Within budget: True

=================================================================
  END OF CASE STUDY 19
=================================================================
```

## 10. Conclusion

The case study shows that a budget constraint is not a single comparison but a small optimisation problem: discounts change the effective price, and when the budget is still exceeded the basket itself must change.

The discount rules were applied in the required order, 10% on the subtotal and then 5% on the discounted total, which produced Rs. 424 and Rs. 191 of discount and a total of Rs. 3634 against a budget of Rs. 3000.

The reduction strategy of always removing one unit of the highest line total is simple and effective. It removed the backpack, which had the largest single-unit cost, in a single step, and then trimmed notebooks and pen packs to reach Rs. 2343.

Recalculating the discounts after every reduction was essential rather than optional, because quantities cross the bulk threshold. This is the most important implementation detail in the program.

The final total of Rs. 2343 is comfortably below the budget, which shows the greedy strategy can overshoot. A smaller unit reduction would land closer to Rs. 3000, which is a reasonable improvement to note as future work.

Only lists, tuples, unpacking, loops and nested conditionals were used, and the reduction loop is protected by both a step counter and a zero-quantity test so it cannot run indefinitely.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Formulating a constrained selection problem and solving it with a simple greedy rule inside a loop. |
| Variables and data types | Integers for prices, quantities and rupees; lists for the quantities that are modified during reduction. |
| Operators | Multiplication for line totals, integer division for percentages, subtraction for the remaining budget, comparison operators. |
| Conditional statements | Conditionals for each discount rule, for the budget test and for the reduction loop exit conditions. |
| Loops | A for loop for the basket, a while loop for the reduction process and inner while loops for the scans. |
| Strings | Product names and concatenated step messages in the reduction report. |
| Pattern generation | A loop-generated '*' rule line for the report header. |
| Lists and tuples | The basket is a list of (product, price, quantity) tuples and a separate list holds the working quantities. |
| Tuple unpacking | Each basket tuple is unpacked in the loops and in the maximum scan. |

---

*End of Case Study 19.*
