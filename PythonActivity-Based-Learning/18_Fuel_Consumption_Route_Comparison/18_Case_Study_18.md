# Case Study 18: Fuel Consumption and Route Comparison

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

A family wants to travel 600 km and must choose among several vehicles. Fuel consumption depends on the mileage of the vehicle, and the cost depends additionally on the price per litre. A safety reserve of 5 litres must always remain in the tank, so a vehicle is fit for the journey only if the fuel required fits inside the capacity that remains after keeping the reserve.

The problem is to write a Python program that computes the fuel required for the journey for each vehicle, protects the reserve, tests whether the journey is feasible, calculates the journey cost, identifies the lowest-cost feasible vehicle, and then uses that vehicle to compare the cost of several routes of different lengths.

## 2. Objectives

The main objective is to design a Python program that processes distance, mileage, fuel price and tank capacity to compare vehicles and routes using only the topics covered in the assigned syllabus. The specific objectives are:

1. Compute the fuel required for a fixed journey distance from the mileage of each vehicle.
2. Protect a reserve quantity of fuel so that the vehicle is never left running on empty.
3. Test feasibility of the journey on the usable tank capacity and compute the journey cost.
4. Identify the lowest-cost feasible vehicle and compare per-route costs for it.

**Syllabus topics exercised:** lists of tuples, unpacking, ceil-by-remainder, comparison and tracking a best value, if-else.

## 3. Assumptions

- The journey is a fixed 600 km one-way trip.
- Mileage is given in kilometres per litre and the fuel price in rupees per litre.
- A reserve of 5 litres must always remain in the tank and is therefore not usable for the journey.
- Fuel required is rounded up to the next whole litre, because fuel is sold and carried in whole litres for planning purposes.
- A journey is feasible only if the fuel required is less than or equal to the usable capacity of the tank.
- If the vehicle needs a refuelling stop, it is reported but the vehicle is not chosen as the recommended option, because the reserve cannot be maintained without a stop.
- Cost excludes tolls, driver allowance, maintenance and tyre wear.
- Route comparison uses three fixed distances and the winning vehicle.

## 4. Algorithm

1. START.
2. Set DISTANCE = 600 and RESERVE_LITRES = 5.
3. Set best_vehicle = '' and best_cost to a very large number.
4. Store vehicle data as a list of tuples: (vehicle, mileage, fuel_price, tank_capacity).
5. Repeat for each vehicle tuple:
    - Unpack vehicle, mileage, price and tank.
    - Compute fuel_needed = DISTANCE // mileage, adding 1 if there is a remainder.
    - Compute usable = tank - RESERVE_LITRES, with a minimum of 0.
    - Compute range_km = usable * mileage.
    - Set feasible = False and refuel_needed = False.
    - If fuel_needed <= usable then set feasible = True.
    - Else if tank > RESERVE_LITRES then set refuel_needed = True.
    - Compute cost = fuel_needed * price.
    - Display mileage, price, tank, usable, range, fuel needed, cost and a note if a refuel stop is required.
    - If feasible is True then increase the feasible count, display 'Feasible: YES' and, if cost < best_cost, set best_cost = cost and best_vehicle = vehicle.
    - Else display 'Feasible: NO'.
6. End of vehicle loop.
7. Display the number of feasible vehicles and the lowest-cost feasible vehicle with its cost.
8. Repeat over the route list [(route_name, distance)] and, using the mileage and price of the best vehicle, compute the fuel and cost of each route and display it.
9. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 18](flowchart.png)

*Figure 18.1: Flowchart for Fuel Consumption and Route Comparison*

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
    DISTANCE <- 600
    RESERVE_LITRES <- 5
    best_cost <- 999999
    best_vehicle <- ''
    feasible_count <- 0
    vehicles <- [(name, mileage, price, tank), ...]

    FOR EACH (vehicle, mileage, price, tank) IN vehicles DO
        fuel_needed <- DISTANCE / mileage
        IF DISTANCE MOD mileage > 0 THEN
            fuel_needed <- fuel_needed + 1
        END IF
        usable <- tank - RESERVE_LITRES
        IF usable < 0 THEN usable <- 0
        range_km <- usable * mileage

        feasible <- FALSE
        refuel_needed <- FALSE
        IF fuel_needed <= usable THEN
            feasible <- TRUE
        ELSE IF tank > RESERVE_LITRES THEN
            refuel_needed <- TRUE
        END IF

        cost <- fuel_needed * price
        DISPLAY vehicle, mileage, range_km, fuel_needed, cost
        IF refuel_needed THEN DISPLAY 'refuel stop required'

        IF feasible THEN
            feasible_count <- feasible_count + 1
            DISPLAY 'Feasible: YES'
            IF cost < best_cost THEN
                best_cost <- cost
                best_vehicle <- vehicle
            END IF
        ELSE
            DISPLAY 'Feasible: NO'
        END IF
    END FOR

    DISPLAY 'Feasible vehicles', feasible_count
    DISPLAY 'Lowest-cost feasible option', best_vehicle, best_cost

    FOR EACH (route_name, dist) IN routes DO
        fuel <- dist / best_mileage
        IF dist MOD best_mileage > 0 THEN fuel <- fuel + 1
        DISPLAY route_name, dist, fuel, fuel * best_price
    END FOR
END
```

## 7. Python Source Code

File: [`18_fuel_comparison.py`](18_fuel_comparison.py)

```python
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
```

## 8. Test Cases

Five vehicles were compared on the same 600 km journey with a 5-litre reserve requirement. The set includes efficient small cars, a large vehicle and one vehicle that cannot complete the trip without breaking the reserve.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Maruti Swift | 22 km/l, Rs. 105/l, 37 l tank | 600 / 22 = 27.27, rounded to 28 litres; usable 32 litres | 28 * 105 = Rs. 2940, feasible | Lowest-cost feasible option | The winner is chosen on cost, not on mileage alone, because price per litre also differs. |
| 2 | Hyundai i20 | 20 km/l, Rs. 105/l | 600 / 20 = 30 litres; usable 32 litres | 30 * 105 = Rs. 3150, feasible | Feasible, not cheapest | Only two litres of margin remain in the tank, which is a useful practical warning. |
| 3 | Honda City | 18 km/l, Rs. 110/l | 600 / 18 = 33.33, rounded to 34 litres; usable 35 litres | 34 * 110 = Rs. 3740, feasible | Feasible, not cheapest | Higher price per litre and lower mileage both push the cost up. |
| 4 | Toyota Innova | 15 km/l, Rs. 110/l, 55 l tank | 40 litres; usable 50 litres | 40 * 110 = Rs. 4400, feasible | Feasible, most expensive | A large tank makes the trip feasible despite poor mileage, but cost is the highest. |
| 5 | Maruti Eeco | 16 km/l, Rs. 105/l, 40 l tank | 600 / 16 = 37.5, rounded to 38 litres; usable 35 litres | 38 * 105 = Rs. 3990, not feasible without a refuel stop | Rejected | This is the key reserve case: the required fuel exceeds usable capacity, so the reserve rule makes the trip infeasible. |
| 6 | Route comparison | 50 km, 600 km, 1200 km for the Swift | 3, 28 and 55 litres after rounding up | Rs. 315, Rs. 2940 and Rs. 5775 | Cost scales linearly apart from rounding | Confirms the same formula works for any distance without code changes. |

**Result:** all 6 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 18.2: Console output produced by running `python3 18_fuel_comparison.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 18: FUEL CONSUMPTION & ROUTE COMPARISON
=================================================================
*****************************************************************
Journey distance: 600 km
Reserve required: 5 litres (must remain in tank)
-----------------------------------------------------------------

Vehicle: Maruti Swift
-----------------------------------------------------------------
  Mileage          : 22 km/l
  Fuel price       : Rs.105/l
  Tank capacity    : 37 l  (usable: 32 l)
  Range on usable  : 704 km
  Fuel needed      : 28 litres
  Journey cost     : Rs.2940
  Feasible: YES

Vehicle: Hyundai i20
-----------------------------------------------------------------
  Mileage          : 20 km/l
  Fuel price       : Rs.105/l
  Tank capacity    : 37 l  (usable: 32 l)
  Range on usable  : 640 km
  Fuel needed      : 30 litres
  Journey cost     : Rs.3150
  Feasible: YES

Vehicle: Honda City
-----------------------------------------------------------------
  Mileage          : 18 km/l
  Fuel price       : Rs.110/l
  Tank capacity    : 40 l  (usable: 35 l)
  Range on usable  : 630 km
  Fuel needed      : 34 litres
  Journey cost     : Rs.3740
  Feasible: YES

Vehicle: Toyota Innova
-----------------------------------------------------------------
  Mileage          : 15 km/l
  Fuel price       : Rs.110/l
  Tank capacity    : 55 l  (usable: 50 l)
  Range on usable  : 750 km
  Fuel needed      : 40 litres
  Journey cost     : Rs.4400
  Feasible: YES

Vehicle: Maruti Eeco
-----------------------------------------------------------------
  Mileage          : 16 km/l
  Fuel price       : Rs.105/l
  Tank capacity    : 40 l  (usable: 35 l)
  Range on usable  : 560 km
  Fuel needed      : 38 litres
  Journey cost     : Rs.3990
  Note: journey exceeds usable range - would need a refuel stop
  Feasible: NO

-----------------------------------------------------------------
COMPARISON SUMMARY
-----------------------------------------------------------------
Feasible vehicles: 4 out of 5
Lowest-cost feasible option: Maruti Swift  (Rs.2940)

Route comparison for Maruti Swift:
-----------------------------------------------------------------
  City route (50 km): 3 litres, Rs.315
  Highway route (600 km): 28 litres, Rs.2940
  Long trip (1200 km): 55 litres, Rs.5775

=================================================================
  END OF CASE STUDY 18
=================================================================
```

## 10. Conclusion

The case study converts a simple mileage formula into a decision model: fuel needed is arithmetic, but feasibility depends on the usable capacity after the reserve is protected, and the recommendation depends on cost among feasible options only.

Four of the five vehicles were feasible. The Maruti Eeco needed 38 litres against a usable capacity of 35 litres, so it was correctly rejected even though it would have been cheaper than the Innova. This shows that cost comparison must be restricted to feasible candidates.

The lowest-cost feasible option was the Maruti Swift at Rs. 2940, which was verified as 28 litres multiplied by Rs. 105. The comparison used both mileage and fuel price, so the recommendation is a true cost comparison rather than a mileage ranking.

Rounding fuel up to the next litre matters at the boundary: the Swift needs 27.27 litres mathematically but must be planned with 28 litres, and this affects both the cost and the feasibility test.

The route comparison reuses the winning vehicle and shows the same formula producing Rs. 315, Rs. 2940 and Rs. 5775 for 50, 600 and 1200 km, which demonstrates that the model is general.

Limitations are the fixed journey length and the absence of a return trip. Both could be added within the syllabus by doubling the distance or by looping over several journey records.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Turning a formula into a multi-criteria decision model with a feasibility filter before an optimisation step. |
| Variables and data types | Integers and reals for distance, mileage, capacity and cost; strings for vehicle names; a running best value. |
| Operators | Integer division and modulus for rounding fuel up, subtraction for usable capacity, multiplication for cost, comparison for the minimum. |
| Conditional statements | if-else-if for the feasibility decision and an if that updates the best value only when the cost is lower. |
| Loops | A for loop over vehicles and a second for loop over routes, each with its own rule line loop. |
| Strings | Vehicle names and a note string that is displayed only when a refuelling stop is required. |
| Pattern generation | A loop prints the '*' rule line before the comparison table. |
| Lists and tuples | Vehicle data is a list of tuples (name, mileage, price, tank) and routes are a list of tuples (route, distance). |
| Tuple unpacking | Four-field and two-field tuples are unpacked directly in the loop headers. |

---

*End of Case Study 18.*
