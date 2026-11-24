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
