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
