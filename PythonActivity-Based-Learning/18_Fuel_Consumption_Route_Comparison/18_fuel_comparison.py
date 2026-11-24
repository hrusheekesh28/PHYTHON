# ============================================================
# Case Study 18: Fuel Consumption and Route Comparison
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 18: FUEL CONSUMPTION & ROUTE COMPARISON")
print("=" * 65)

DISTANCE = 600          # km (one-way journey)
RESERVE_LITRES = 5      # must keep this much fuel in reserve

# Vehicle data: list of tuples
# (vehicle, mileage_km_per_litre, fuel_price_per_litre, tank_capacity)
vehicles = [
    ("Maruti Swift", 22, 105, 37),
    ("Hyundai i20", 20, 105, 37),
    ("Honda City", 18, 110, 40),
    ("Toyota Innova", 15, 110, 55),
    ("Maruti Eeco", 16, 105, 40),
]

# Pattern generation
for i in range(65):
    print("*", end="")
print()

print("Journey distance: " + str(DISTANCE) + " km")
print("Reserve required: " + str(RESERVE_LITRES) + " litres (must remain in tank)")
print("-" * 65)

best_vehicle = ""
best_cost = 999999
feasible_count = 0

for vehicle, mileage, price, tank in vehicles:   # unpacking
    print("\nVehicle: " + vehicle)
    print("-" * 65)

    # Fuel required for full journey
    fuel_needed = DISTANCE // mileage
    if DISTANCE % mileage > 0:
        fuel_needed = fuel_needed + 1   # round up

    # Usable fuel (tank minus reserve)
    usable = tank - RESERVE_LITRES
    if usable < 0:
        usable = 0

    # Range on usable fuel
    range_km = usable * mileage

    # Feasibility: can complete journey without refuelling AND keep reserve?
    # If fuel_needed <= usable -> feasible without refuel
    # Else -> needs refuel, but still feasible if tank >= reserve + 1 (can refuel en route)
    # Feasible only if the whole journey fits in usable fuel (reserve protected)
    feasible = False
    refuel_needed = False
    if fuel_needed <= usable:
        feasible = True
    elif tank > RESERVE_LITRES:
        refuel_needed = True

    cost = fuel_needed * price

    print("  Mileage          : " + str(mileage) + " km/l")
    print("  Fuel price       : Rs." + str(price) + "/l")
    print("  Tank capacity    : " + str(tank) + " l  (usable: " + str(usable) + " l)")
    print("  Range on usable  : " + str(range_km) + " km")
    print("  Fuel needed      : " + str(fuel_needed) + " litres")
    print("  Journey cost     : Rs." + str(cost))
    if refuel_needed:
        print("  Note: journey exceeds usable range - would need a refuel stop")
    if feasible:
        feasible_count = feasible_count + 1
        print("  Feasible: YES")
        if cost < best_cost:
            best_cost = cost
            best_vehicle = vehicle
    else:
        print("  Feasible: NO")

print("\n" + "-" * 65)
print("COMPARISON SUMMARY")
print("-" * 65)
print("Feasible vehicles: " + str(feasible_count) + " out of " + str(len(vehicles)))
print("Lowest-cost feasible option: " + best_vehicle + "  (Rs." + str(best_cost) + ")")

# Route comparison: same best vehicle, different distances
print("\nRoute comparison for " + best_vehicle + ":")
print("-" * 65)
routes = [("City route", 50), ("Highway route", 600), ("Long trip", 1200)]
# Find best vehicle mileage/price again by loop
best_mileage = 0
best_price = 0
for vehicle, mileage, price, tank in vehicles:
    if vehicle == best_vehicle:
        best_mileage = mileage
        best_price = price

for route_name, dist in routes:   # unpacking
    fuel = dist // best_mileage
    if dist % best_mileage > 0:
        fuel = fuel + 1
    print("  " + route_name + " (" + str(dist) + " km): " + str(fuel) +
          " litres, Rs." + str(fuel * best_price))

print("\n" + "=" * 65)
print("  END OF CASE STUDY 18")
print("=" * 65)
