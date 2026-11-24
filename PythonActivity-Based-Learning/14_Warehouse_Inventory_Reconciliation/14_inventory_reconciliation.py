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
