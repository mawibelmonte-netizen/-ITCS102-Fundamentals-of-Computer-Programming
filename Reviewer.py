# ============================================================
# BUSINESS LOAN EVALUATION SYSTEM
# ============================================================

import random

print(">>__________________________________________________<<")
print("         BUSINESS LOAN EVALUATION SYSTEM")
print(">>__________________________________________________<<")

# ============================================================
# APPLICANT INFORMATION
# ============================================================

applicant_name = input("Applicant Name --> ")

owner_age = int(input("Input your age --> "))
business_years = float(input("How many years has your business operated? --> "))

has_defaults = input(
    "Has your company experienced bankruptcy? (yes/no) --> "
).lower() == "yes"

print(">>__________________________________________________<<")

# ============================================================
# ELIGIBILITY CHECK
# ============================================================

if owner_age >= 21 and business_years >= 2.0 and not has_defaults:

    monthly_rev = float(input("Input your monthly revenue --> "))
    credit_score = int(input("Input your credit score --> "))

    collateral = input(
        "Do you have collateral? (yes/no) --> "
    ).lower() == "yes"

    print(">>__________________________________________________<<")

    max_loan = 0
    loan_tier = ""

    # ========================================================
    # TIER 1
    # ========================================================

    if credit_score >= 720:

        loan_tier = "Tier 1"

        max_loan = monthly_rev * 3

        if monthly_rev >= 50000:
            dinterest = 0.015
        else:
            dinterest = 0.025

    # ========================================================
    # TIER 2
    # ========================================================

    elif 620 <= credit_score < 720:

        loan_tier = "Tier 2"

        max_loan = monthly_rev * 1.5

        if business_years >= 5:
            dinterest = 0.020
        else:
            dinterest = 0.035

    # ========================================================
    # CREDIT SCORE REJECTION
    # ========================================================

    else:
        print("REJECTED: Credit score below minimum requirement.")
        exit()

    pinterest = dinterest * 100

    # ========================================================
    # COLLATERAL CHECK
    # ========================================================

    if collateral:

        collateral_name = input("What is your collateral? --> ")
        collateral_value = float(
            input("What is the value of your collateral? --> ")
        )

        if collateral_value >= max_loan:
            print("Collateral Verification: PASSED")
        else:
            print("REJECTED: Insufficient collateral value.")
            exit()

    else:
        print("REJECTED: Collateral is required.")
        exit()

    # ========================================================
    # SURCHARGE CHECK
    # ========================================================

    if collateral_value % 5000 != 0:
        surcharge = 250
    else:
        surcharge = 0

    print(">>__________________________________________________<<")

    loan = float(input("Desired Loan Amount --> "))

    print(">>__________________________________________________<<")

    # ========================================================
    # LOAN LIMIT CHECK
    # ========================================================

    if loan > max_loan:
        print("REJECTED: Requested loan exceeds maximum limit.")
        exit()

    # ========================================================
    # COMPUTATIONS
    # ========================================================

    interest_amount = loan * dinterest
    total_payment = loan + interest_amount + surcharge

    application_id = random.randint(1000, 9999)

    # ========================================================
    # APPROVAL OUTPUT
    # ========================================================

    print("\nPROCESSING APPLICATION...")
    print("APPLICATION APPROVED!")
    print("")

    print("APPLICATION ID :", application_id)
    print("APPLICANT      :", applicant_name)
    print("LOAN TIER      :", loan_tier)
    print("BUSINESS AGE   :", business_years, "years")
    print("CREDIT SCORE   :", credit_score)

    print("\n========= LOAN SUMMARY =========")
    print("Approved Loan  : ₱", format(loan, ",.2f"))
    print("Maximum Limit  : ₱", format(max_loan, ",.2f"))
    print("Interest Rate  :", format(pinterest, ".2f"), "%")
    print("Interest Amount: ₱", format(interest_amount, ",.2f"))
    print("Surcharge      : ₱", format(surcharge, ",.2f"))
    print("Collateral     :", collateral_name)
    print("Collateral Val.: ₱", format(collateral_value, ",.2f"))
    print("--------------------------------")
    print("Total Payment  : ₱", format(total_payment, ",.2f"))
    print("================================")

    print("\nThank you for using the Business Loan Evaluation System.")

else:

    print("REJECTED: High Risk Application or Ineligible Owner.")
    print(">>__________________________________________________<<")