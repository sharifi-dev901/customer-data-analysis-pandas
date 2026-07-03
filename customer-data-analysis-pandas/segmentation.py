import pandas as pd


def segment(df):

    df["Segment"] = pd.cut(
        df["Spending_Score"],
        bins=3,
        labels=["low", "medium", "high"],
    )

    return df


def segment_analysis(df):

    analysis = {
        "Customer Count": df["Segment"].value_counts(),
        "Average Income": df.groupby("Segment")["Income"].mean(),
        "Average Purchase": df.groupby("Segment")["Last_Purchase_Amount"].mean(),
        "Average Frequency": df.groupby("Segment")["Purchase_Frequency"].mean(),
        "Average Age": df.groupby("Segment")["Age"].mean(),
    }

    return analysis