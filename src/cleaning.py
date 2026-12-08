
"""
Reusable data cleaning functions for the PesaPap capstone.
"""

import pandas as pd


def clean_data(df):
    """
    Clean transaction data and return the cleaned DataFrame
    together with a cleaning log.

    Cleaning operations:
    1. Remove duplicate transaction IDs.
    2. Remove records with missing transaction amounts.
    3. Remove records with non-positive transaction amounts.
    4. Remove records with invalid transaction statuses.
    5. Standardise product names.

    Returns:
        tuple: (cleaned_dataframe, cleaning_log_dataframe)
    """

    required_columns = [
        "txn_id",
        "product",
        "amount_kes",
        "txn_status"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    cleaned = df.copy()
    log_entries = []

    # 1. Remove duplicate transaction IDs
    before = len(cleaned)
    cleaned = cleaned.drop_duplicates(
        subset=["txn_id"],
        keep="first"
    )
    removed = before - len(cleaned)

    log_entries.append({
        "cleaning_action": "Remove duplicate transaction IDs",
        "rows_affected": removed,
        "details": "Kept the first occurrence of each transaction ID."
    })

    # 2. Remove missing transaction amounts
    missing_amounts = cleaned["amount_kes"].isna()
    affected = int(missing_amounts.sum())

    cleaned = cleaned.loc[~missing_amounts].copy()

    log_entries.append({
        "cleaning_action": "Remove missing transaction amounts",
        "rows_affected": affected,
        "details": "Removed records without a transaction amount."
    })

    # 3. Remove non-positive transaction amounts
    invalid_amounts = cleaned["amount_kes"] <= 0
    affected = int(invalid_amounts.sum())

    cleaned = cleaned.loc[~invalid_amounts].copy()

    log_entries.append({
        "cleaning_action": "Remove non-positive transaction amounts",
        "rows_affected": affected,
        "details": "Removed zero or negative transaction amounts."
    })

    # 4. Remove invalid transaction statuses
    valid_statuses = [
        "Successful",
        "Failed",
        "Reversed"
    ]

    invalid_statuses = ~cleaned["txn_status"].isin(
        valid_statuses
    )
    affected = int(invalid_statuses.sum())

    cleaned = cleaned.loc[~invalid_statuses].copy()

    log_entries.append({
        "cleaning_action": "Remove invalid transaction statuses",
        "rows_affected": affected,
        "details": "Retained only recognised transaction statuses."
    })

    # 5. Standardise product names
    original_products = cleaned["product"].copy()

    cleaned["product"] = (
        cleaned["product"]
        .str.strip()
        .str.title()
    )

    affected = int(
        original_products.ne(cleaned["product"]).sum()
    )

    log_entries.append({
        "cleaning_action": "Standardise product names",
        "rows_affected": affected,
        "details": "Removed surrounding spaces and standardised title case."
    })

    cleaning_log = pd.DataFrame(log_entries)

    return cleaned.reset_index(drop=True), cleaning_log
