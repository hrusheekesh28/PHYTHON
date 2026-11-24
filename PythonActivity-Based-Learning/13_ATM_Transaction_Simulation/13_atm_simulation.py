# ============================================================
# Case Study 13: ATM Transaction Sequence Simulation
# Syllabus: variables, data types, operators, conditionals,
#           loops, strings, lists, tuples, unpacking
# ============================================================

print("=" * 65)
print("  CASE STUDY 13: ATM TRANSACTION SEQUENCE SIMULATION")
print("=" * 65)

OPENING_BALANCE = 50000
PER_TXN_LIMIT = 20000      # max per withdrawal
DAILY_LIMIT = 40000        # max total withdrawn per day

# Transaction sequence: list of tuples (type, amount)
# "D" = Deposit, "W" = Withdrawal
transactions = [
    ("D", 10000),
    ("W", 15000),
    ("W", 25000),   # exceeds per-transaction limit -> reject
    ("W", 5000),
    ("D", -2000),   # invalid amount -> reject
    ("W", 45000),   # exceeds balance / daily limit -> reject
    ("W", 10000),
    ("D", 5000),
    ("W", 0),       # invalid amount -> reject
    ("W", 8000),
]

balance = OPENING_BALANCE
total_deposited = 0
total_withdrawn = 0
accepted = 0
rejected = 0

print("Opening balance: Rs." + str(balance))
print("Per-transaction withdrawal limit: Rs." + str(PER_TXN_LIMIT))
print("Daily withdrawal limit: Rs." + str(DAILY_LIMIT))
print("-" * 65)

# Pattern generation
for i in range(65):
    print("*", end="")
print()

txn_number = 0
for txn_type, amount in transactions:   # tuple unpacking
    txn_number = txn_number + 1
    print("\nTxn " + str(txn_number) + ": " + txn_type + " Rs." + str(amount))

    # ---- Validation ----
    if amount <= 0:
        print("  REJECTED: amount must be greater than zero.")
        rejected = rejected + 1
        continue

    if txn_type == "D":
        balance = balance + amount
        total_deposited = total_deposited + amount
        accepted = accepted + 1
        print("  ACCEPTED: Deposit successful. New balance: Rs." + str(balance))

    elif txn_type == "W":
        # Check limits in order
        if amount > PER_TXN_LIMIT:
            print("  REJECTED: exceeds per-transaction limit Rs." + str(PER_TXN_LIMIT))
            rejected = rejected + 1
        elif total_withdrawn + amount > DAILY_LIMIT:
            print("  REJECTED: exceeds daily withdrawal limit Rs." + str(DAILY_LIMIT))
            rejected = rejected + 1
        elif amount > balance:
            print("  REJECTED: insufficient balance (Rs." + str(balance) + ").")
            rejected = rejected + 1
        else:
            balance = balance - amount
            total_withdrawn = total_withdrawn + amount
            accepted = accepted + 1
            print("  ACCEPTED: Withdrawal successful. New balance: Rs." + str(balance))
    else:
        print("  REJECTED: unknown transaction type.")
        rejected = rejected + 1

print("\n" + "-" * 65)
print("TRANSACTION SUMMARY")
print("-" * 65)
print("Total transactions : " + str(txn_number))
print("Accepted           : " + str(accepted))
print("Rejected           : " + str(rejected))
print("Total deposited    : Rs." + str(total_deposited))
print("Total withdrawn    : Rs." + str(total_withdrawn))
print("Closing balance    : Rs." + str(balance))
print("=" * 65)
print("  END OF CASE STUDY 13")
print("=" * 65)
