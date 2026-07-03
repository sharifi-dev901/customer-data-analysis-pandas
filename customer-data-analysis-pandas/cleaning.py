import pandas as pd

def clean_data(df):
    df = df.drop_duplicates(
        subset=[
            "Number",
            "Age",
            "Income",
            "Spending_Score",
            "Membership_Years",
            "Purchase_Frequency",
            "Last_Purchase_Amount",
        ]
    )

    df = df.dropna(
        subset=[
            "Number",
            "Age",
            "Income",
            "Spending_Score",
            "Membership_Years",
            "Purchase_Frequency",
            "Last_Purchase_Amount",
        ]
    )

    return df