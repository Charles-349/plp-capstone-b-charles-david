
from pathlib import Path

import numpy as np
import pandas as pd


# Reproducible random generator
rng = np.random.default_rng(77)

# Output directory
DATA_DIR = Path(__file__).resolve().parent
DATA_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 1. Generate users
# --------------------------------------------------

n_users = 3000

signup_dates = (
    pd.Timestamp("2026-01-01")
    + pd.to_timedelta(rng.integers(0, 120, n_users), unit="D")
)

users = pd.DataFrame({
    "user_id": [f"USR{i:05d}" for i in range(1, n_users + 1)],
    "signup_date": signup_dates.strftime("%Y-%m-%d"),
    "county": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        n_users
    ),
    "acquisition_channel": rng.choice(
        ["Referral", "Social Media", "Agent", "Search"],
        n_users,
        p=[0.25, 0.30, 0.30, 0.15]
    ),
    "age_band": rng.choice(
        ["18-24", "25-34", "35-44", "45-54", "55+"],
        n_users,
        p=[0.20, 0.35, 0.25, 0.13, 0.07]
    ),
    "customer_segment": rng.choice(
        ["Personal", "Small Business", "Micro Business"],
        n_users,
        p=[0.65, 0.25, 0.10]
    ),
    "device_type": rng.choice(
        ["Android", "iOS", "USSD"],
        n_users,
        p=[0.70, 0.15, 0.15]
    ),
    "registration_status": rng.choice(
        ["Verified", "Pending"],
        n_users,
        p=[0.90, 0.10]
    )
})


# --------------------------------------------------
# 2. Generate transactions
# --------------------------------------------------

n_transactions = 15000

user_indices = rng.integers(0, n_users, n_transactions)

transaction_dates = []

for user_index in user_indices:
    signup_date = signup_dates[user_index]
    days_available = (
        pd.Timestamp("2026-06-30") - signup_date
    ).days

    transaction_day = rng.integers(0, days_available + 1)

    transaction_dates.append(
        signup_date + pd.Timedelta(days=int(transaction_day))
    )

transactions = pd.DataFrame({
    "txn_id": [f"TXN{i:06d}" for i in range(1, n_transactions + 1)],
    "user_id": users["user_id"].to_numpy()[user_indices],
    "txn_date": pd.to_datetime(transaction_dates).strftime("%Y-%m-%d"),
    "product": rng.choice(
        ["Send Money", "Airtime", "Bill Pay", "Merchant Pay", "Withdraw"],
        n_transactions,
        p=[0.35, 0.20, 0.15, 0.20, 0.10]
    ),
    "amount_kes": rng.lognormal(6.8, 0.9, n_transactions).round(2),
    "txn_type": rng.choice(
        ["Transfer", "Payment", "Purchase", "Withdrawal"],
        n_transactions
    ),
    "payment_channel": rng.choice(
        ["App", "USSD", "Agent"],
        n_transactions,
        p=[0.60, 0.25, 0.15]
    ),
    "merchant_category": rng.choice(
        ["Retail", "Utilities", "Transport", "Telecom", "Other"],
        n_transactions
    ),
    "txn_status": rng.choice(
        ["Successful", "Failed", "Reversed"],
        n_transactions,
        p=[0.92, 0.05, 0.03]
    )
})


# --------------------------------------------------
# 3. Introduce controlled data-quality issues
# --------------------------------------------------

# Missing transaction amounts
missing_amount_indices = rng.choice(
    transactions.index, size=30, replace=False
)
transactions.loc[missing_amount_indices, "amount_kes"] = np.nan

# Invalid negative transaction amounts
negative_amount_indices = rng.choice(
    transactions.index.difference(missing_amount_indices),
    size=15,
    replace=False
)
transactions.loc[negative_amount_indices, "amount_kes"] = -100

# Inconsistent product formatting
format_indices = rng.choice(
    transactions.index, size=100, replace=False
)
transactions.loc[format_indices, "product"] = (
    transactions.loc[format_indices, "product"].str.upper()
)

# Invalid transaction status values
invalid_status_indices = rng.choice(
    transactions.index, size=10, replace=False
)
transactions.loc[invalid_status_indices, "txn_status"] = "Unknown"

# Duplicate transaction records
duplicate_rows = transactions.sample(
    n=20, random_state=77
)
transactions = pd.concat(
    [transactions, duplicate_rows],
    ignore_index=True
)


# --------------------------------------------------
# 4. Generate experiment records
# --------------------------------------------------

experiment = pd.DataFrame({
    "user_id": users["user_id"],
    "group": rng.choice(["A", "B"], n_users)
})

group_b = experiment["group"] == "B"

probabilities = np.where(group_b, 0.14, 0.11)

experiment["converted"] = (
    rng.random(n_users) < probabilities
).astype(int)


# --------------------------------------------------
# 5. Save datasets
# --------------------------------------------------

users.to_csv(DATA_DIR / "users.csv", index=False)
transactions.to_csv(DATA_DIR / "transactions.csv", index=False)
experiment.to_csv(DATA_DIR / "experiment.csv", index=False)

print("Synthetic PesaPap datasets generated successfully.")
print(f"Users: {len(users):,} rows, {len(users.columns)} columns")
print(
    f"Transactions: {len(transactions):,} rows, "
    f"{len(transactions.columns)} columns"
)
print(
    f"Experiment: {len(experiment):,} rows, "
    f"{len(experiment.columns)} columns"
)
