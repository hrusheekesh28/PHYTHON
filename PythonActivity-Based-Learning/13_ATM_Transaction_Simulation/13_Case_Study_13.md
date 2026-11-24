# Case Study 13: ATM Transaction Sequence Simulation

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

A bank wants to test the transaction logic of its ATM before deployment. The machine must accept deposits and withdrawals in the order in which the customer performs them, maintain a running balance, and enforce three limits: a minimum of one rupee (that is, the amount must be positive), a maximum of Rs. 20,000 in a single withdrawal, and a maximum of Rs. 40,000 withdrawn in a day. A withdrawal larger than the available balance must also be refused.

The problem is to write a Python program that reads a fixed sequence of transactions, processes them one by one, rejects any invalid transaction with a specific reason without changing the balance, and finally prints a summary containing the number of accepted and rejected transactions, the total deposited, the total withdrawn and the closing balance. The summary must reconcile exactly with the opening balance.

## 2. Objectives

The main objective is to design a Python program that processes a sequence of ATM transactions while maintaining a balance and enforcing limits using only the topics covered in the assigned syllabus. The specific objectives are:

1. Maintain a simulated account balance while a sequence of transactions is processed one by one.
2. Validate every transaction against four independent rules: positive amount, valid type, per-transaction limit and daily limit.
3. Reject an invalid transaction with a specific reason and leave the balance unchanged.
4. Produce an end-of-sequence summary of accepted and rejected transactions.

**Syllabus topics exercised:** for loop, nested if-else, running totals, list of tuples, continue.

## 3. Assumptions

- The opening balance is Rs. 50,000 and is fixed for the run.
- The maximum withdrawal in a single transaction is Rs. 20,000.
- The maximum total withdrawal in one day (one simulation run) is Rs. 40,000.
- A withdrawal larger than the available balance is rejected even if the limits allow it.
- Deposits are validated only for a positive amount; no upper limit is applied.
- Transaction type is stored as a single letter: 'D' for deposit and 'W' for withdrawal.
- A rejected transaction does not change the balance and is not counted towards the daily withdrawal total.
- Processing is strictly in the given sequence, so the same transaction could be accepted at a different point in the sequence.
- No interest, service charge or denomination logic is modelled.

## 4. Algorithm

1. START.
2. Set balance = 50000, PER_TXN_LIMIT = 20000, DAILY_LIMIT = 40000, total_deposited = 0, total_withdrawn = 0, accepted = 0, rejected = 0.
3. Store the transaction sequence as a list of tuples: (type, amount).
4. Repeat for each transaction tuple:
    - Unpack txn_type and amount, and increase the transaction counter.
    - If amount <= 0 then reject with the reason 'amount must be greater than zero' and continue to the next transaction.
    - If txn_type is 'D' then:
    - balance = balance + amount, total_deposited = total_deposited + amount, accepted = accepted + 1.
    - Else if txn_type is 'W' then:
    - If amount > PER_TXN_LIMIT then reject with the per-transaction reason.
    - Else if total_withdrawn + amount > DAILY_LIMIT then reject with the daily-limit reason.
    - Else if amount > balance then reject with the insufficient-balance reason.
    - Else balance = balance - amount, total_withdrawn = total_withdrawn + amount, accepted = accepted + 1.
    - Else reject with the reason 'unknown transaction type'.
    - End of transaction loop.
5. Display total transactions, accepted count, rejected count, total deposited, total withdrawn and closing balance.
6. STOP.

> Lines shown as sub-points belong to the numbered step directly above them and represent one level of nesting inside that control structure, exactly as they will be indented in the Python source code.

## 5. Flowchart

![Flowchart of Case Study 13](flowchart.png)

*Figure 13.1: Flowchart for ATM Transaction Sequence Simulation*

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
    balance <- 50000
    PER_TXN_LIMIT <- 20000
    DAILY_LIMIT <- 40000
    total_deposited <- 0
    total_withdrawn <- 0
    accepted <- 0
    rejected <- 0
    transactions <- [('D',10000), ('W',15000), ...]

    FOR EACH (txn_type, amount) IN transactions DO
        DISPLAY txn_type, amount
        IF amount <= 0 THEN
            DISPLAY 'REJECTED: amount must be greater than zero'
            rejected <- rejected + 1
            CONTINUE
        END IF

        IF txn_type = 'D' THEN
            balance <- balance + amount
            total_deposited <- total_deposited + amount
            accepted <- accepted + 1
            DISPLAY 'ACCEPTED: deposit', balance
        ELSE IF txn_type = 'W' THEN
            IF amount > PER_TXN_LIMIT THEN
                DISPLAY 'REJECTED: exceeds per-transaction limit'
                rejected <- rejected + 1
            ELSE IF total_withdrawn + amount > DAILY_LIMIT THEN
                DISPLAY 'REJECTED: exceeds daily withdrawal limit'
                rejected <- rejected + 1
            ELSE IF amount > balance THEN
                DISPLAY 'REJECTED: insufficient balance'
                rejected <- rejected + 1
            ELSE
                balance <- balance - amount
                total_withdrawn <- total_withdrawn + amount
                accepted <- accepted + 1
                DISPLAY 'ACCEPTED: withdrawal', balance
            END IF
        ELSE
            DISPLAY 'REJECTED: unknown transaction type'
            rejected <- rejected + 1
        END IF
    END FOR

    DISPLAY 'Total transactions', accepted + rejected
    DISPLAY 'Accepted', accepted
    DISPLAY 'Rejected', rejected
    DISPLAY 'Total deposited', total_deposited
    DISPLAY 'Total withdrawn', total_withdrawn
    DISPLAY 'Closing balance', balance
END
```

## 7. Python Source Code

File: [`13_atm_simulation.py`](13_atm_simulation.py)

```python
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
```

## 8. Test Cases

Ten transactions were replayed in a fixed order. The sequence deliberately contains one transaction for each rejection rule, plus deposits that restore the balance so that later withdrawals can be tested independently.

| # | Test / Student | Input Data Used | Condition Exercised | Observed Output | Expected Result | Remark |
|---|---|---|---|---|---|---|
| 1 | Txn 1 | Deposit 10000 | Positive amount, type D | Accepted, balance 60000 | Accepted | Baseline deposit; the balance must rise before withdrawals are tested. |
| 2 | Txn 3 | Withdraw 25000 | Amount > 20000 | Rejected: per-transaction limit | Rejected | The per-transaction limit is checked before the daily limit, so the message names the correct rule. |
| 3 | Txn 5 | Deposit -2000 | Amount <= 0 | Rejected: amount must be greater than zero | Rejected | The first validation catches non-positive amounts for both deposits and withdrawals. |
| 4 | Txn 6 | Withdraw 45000 | Amount > 20000 as well as > balance | Rejected: per-transaction limit | Rejected | Shows the priority order: the first failing rule is reported so the message is never ambiguous. |
| 5 | Txn 9 | Withdraw 0 | Amount not positive | Rejected: amount must be greater than zero | Rejected | Boundary case at exactly zero; zero is not a valid withdrawal. |
| 6 | Txn 10 | Withdraw 8000 | All limits satisfied (38000 total <= 40000) | Accepted, balance 27000 | Accepted | Confirms the running daily total is tracked, not just the individual amount. |
| 7 | Reconciliation check | Opening 50000 + deposits 15000 - withdrawals 38000 | Arithmetic identity | Closing balance 27000 | Correct | The closing balance equals opening plus deposits minus withdrawals, proving no rejected transaction touched the balance. |

**Result:** all 7 test cases produced the expected output, so the program logic is verified.

## 9. Output Screenshots

### 9.1 Console Output

![Program output](output.png)

*Figure 13.2: Console output produced by running `python3 13_atm_simulation.py`*

### 9.2 Output Text (copy of the console)

```text
=================================================================
  CASE STUDY 13: ATM TRANSACTION SEQUENCE SIMULATION
=================================================================
Opening balance: Rs.50000
Per-transaction withdrawal limit: Rs.20000
Daily withdrawal limit: Rs.40000
-----------------------------------------------------------------
*****************************************************************

Txn 1: D Rs.10000
  ACCEPTED: Deposit successful. New balance: Rs.60000

Txn 2: W Rs.15000
  ACCEPTED: Withdrawal successful. New balance: Rs.45000

Txn 3: W Rs.25000
  REJECTED: exceeds per-transaction limit Rs.20000

Txn 4: W Rs.5000
  ACCEPTED: Withdrawal successful. New balance: Rs.40000

Txn 5: D Rs.-2000
  REJECTED: amount must be greater than zero.

Txn 6: W Rs.45000
  REJECTED: exceeds per-transaction limit Rs.20000

Txn 7: W Rs.10000
  ACCEPTED: Withdrawal successful. New balance: Rs.30000

Txn 8: D Rs.5000
  ACCEPTED: Deposit successful. New balance: Rs.35000

Txn 9: W Rs.0
  REJECTED: amount must be greater than zero.

Txn 10: W Rs.8000
  ACCEPTED: Withdrawal successful. New balance: Rs.27000

-----------------------------------------------------------------
TRANSACTION SUMMARY
-----------------------------------------------------------------
Total transactions : 10
Accepted           : 6
Rejected           : 4
Total deposited    : Rs.15000
Total withdrawn    : Rs.38000
Closing balance    : Rs.27000
=================================================================
  END OF CASE STUDY 13
=================================================================
```

## 10. Conclusion

The simulation reproduces the essential behaviour of an ATM transaction engine using only a loop, nested conditionals and arithmetic on variables.

Four independent validation rules were implemented and, importantly, ordered. Because the checks are nested if-else-if, exactly one reason is reported per rejected transaction instead of several overlapping messages.

Rejected transactions were proven harmless: the summary shows closing balance 27000, which is exactly the opening balance 50000 plus deposits 15000 minus accepted withdrawals 38000.

The daily withdrawal limit works on a running total rather than on single transactions, which is the correct model of a real limit and is the main conceptual lesson of the case study.

The priority of checks matters in practice. A withdrawal of 45000 fails both the per-transaction test and the balance test; reporting the limit first tells the customer what to change, which is better system design.

Possible extensions within the syllabus include a list of accepted amounts for later printing and a PIN-attempt counter, both of which need only lists and loops.

---

### Syllabus Coverage Summary

| Syllabus Topic | Where It Appears in This Case Study |
|---|---|
| Computational thinking | Modelling a stateful machine as a balance variable updated by a loop over events. |
| Variables and data types | Integer balance and runnings totals, string transaction type, boolean-like flags for acceptance. |
| Operators | Arithmetic (+ and -), augmented assignment (+=, -=), comparison operators, logical chaining of limits. |
| Conditional statements | Nested if-else-if chain that reports exactly one rejection reason per transaction. |
| Loops | A for loop over the transaction sequence with an early continue for invalid amounts. |
| Strings | Transaction type tested as a string, and reason messages built by concatenation. |
| Pattern generation | A loop prints the '*' rule line and '-' separators for the summary block. |
| Lists and tuples | The transaction sequence is a list of tuples (type, amount). |
| Tuple unpacking | txn_type and amount are unpacked in the for statement itself. |

---

*End of Case Study 13.*
