import pandas as pd


def analysis_data(df):
    return df.describe()


def filter_spending_score(df):
    return df[df["Spending_Score"] > 80]


def income_mean(df):
    return df["Income"].mean()


def highest_purchase_amount(df):
    return df["Last_Purchase_Amount"].max()


def lowest_purchase_amount(df):
    return df["Last_Purchase_Amount"].min()


def top_income(df):
    return df.nlargest(5, "Income")


def top_last_purchase_amount(df):
    return df.nlargest(5, "Last_Purchase_Amount")


def generate_report(df):

    report = {
        "Total Customers": len(df),
        "Average Age": round(df["Age"].mean(), 2),
        "Average Income": round(df["Income"].mean(), 2),
        "High Spending Customers": len(df[df["Spending_Score"] > 80]),
        "Highest Purchase": df["Last_Purchase_Amount"].max(),
    }

    return report