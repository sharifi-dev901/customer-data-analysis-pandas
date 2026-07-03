import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from cleaning import clean_data
from segmentation import segment

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Customer Dashboard", layout="wide")

st.title("📊 Customer Analytics Dashboard")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("Customer Purchase Data.csv")

# ---------------- CLEAN + SEGMENT ----------------
df = clean_data(df)
df = segment(df)

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.header("Filter Data")

segment_filter = st.sidebar.selectbox(
    "Select Segment",
    ["all", "low", "medium", "high"]
)

if segment_filter != "all":
    df = df[df["Segment"] == segment_filter]

# ---------------- KPI ----------------
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", len(df))
col2.metric("Avg Income", round(df["Income"].mean(), 2))
col3.metric("Avg Purchase", round(df["Last_Purchase_Amount"].mean(), 2))
col4.metric("Avg Frequency", round(df["Purchase_Frequency"].mean(), 2))

# ---------------- HISTOGRAMS ----------------
st.subheader("📊 Distributions")

fig1, ax1 = plt.subplots()
ax1.hist(df["Income"], bins=20, color="skyblue")
ax1.set_xlabel("Income")
ax1.set_ylabel("Frequency")
ax1.set_title("Income Distribution")
st.pyplot(fig1)

fig2, ax2 = plt.subplots()
ax2.hist(df["Age"], bins=20, color="orange")
ax2.set_xlabel("Age")
ax2.set_ylabel("Frequency")
ax2.set_title("Age Distribution")
st.pyplot(fig2)

fig3, ax3 = plt.subplots()
ax3.hist(df["Last_Purchase_Amount"], bins=20, color="green")
ax3.set_xlabel("Last Purchase Amount")
ax3.set_ylabel("Frequency")
ax3.set_title("Last Purchase Amount Distribution")
st.pyplot(fig3)

# ---------------- SEGMENT ANALYSIS ----------------
st.subheader("📊 Segment Analysis")

fig4, ax4 = plt.subplots()

segment_counts = df["Segment"].value_counts()
ax4.bar(segment_counts.index, segment_counts.values, color="purple")

ax4.set_xlabel("Segment")
ax4.set_ylabel("Number of Customers")
ax4.set_title("Customer Count by Segment")

st.pyplot(fig4)

# ---------------- AVERAGE INCOME BY SEGMENT ----------------
fig5, ax5 = plt.subplots()

income_by_segment = df.groupby("Segment")["Income"].mean()
ax5.bar(income_by_segment.index, income_by_segment.values, color="red")

ax5.set_xlabel("Segment")
ax5.set_ylabel("Average Income")
ax5.set_title("Average Income by Segment")

st.pyplot(fig5)

# ---------------- PIE CHART ----------------
st.subheader("🥧 Segment Distribution")

fig6, ax6 = plt.subplots()

ax6.pie(
    segment_counts.values,
    labels=segment_counts.index,
    autopct="%1.1f%%"
)

ax6.set_title("Segment Share")
st.pyplot(fig6)

# ---------------- SCATTER PLOTS ----------------
st.subheader("📉 Relationships")

fig7, ax7 = plt.subplots()
ax7.scatter(df["Income"], df["Last_Purchase_Amount"], alpha=0.6)
ax7.set_xlabel("Income")
ax7.set_ylabel("Last Purchase Amount")
ax7.set_title("Income vs Purchase Amount")
st.pyplot(fig7)

fig8, ax8 = plt.subplots()
ax8.scatter(df["Age"], df["Spending_Score"], alpha=0.6)
ax8.set_xlabel("Age")
ax8.set_ylabel("Spending Score")
ax8.set_title("Age vs Spending Score")
st.pyplot(fig8)

# ---------------- RAW DATA ----------------
st.subheader("📄 Data Preview")
st.dataframe(df)