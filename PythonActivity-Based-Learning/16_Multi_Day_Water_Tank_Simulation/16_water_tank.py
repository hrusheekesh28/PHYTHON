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
