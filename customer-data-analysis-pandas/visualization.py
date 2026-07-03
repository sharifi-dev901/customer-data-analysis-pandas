import pandas as pd
import matplotlib.pyplot as plt
def histogram(df):
    plt.hist(df["Income"])
    plt.title("Income Distribution")
    plt.xlabel("Income")
    plt.ylabel("Number of Customers")
    plt.show()

    plt.hist(df["Spending_Score"])
    plt.title("Spending_Score Distribution")
    plt.xlabel("Spending_Score")
    plt.ylabel("Number of Customers")
    plt.show()



    plt.hist(df["Age"])
    plt.title("Age Distribution ")
    plt.xlabel("Age")
    plt.ylabel("Number of Customers")
    plt.show()

    plt.hist(df["Last_Purchase_Amount"])
    plt.title("Last_Purchase_Amount Distribution ")
    plt.xlabel("Last_Purchase_Amount")
    plt.ylabel("Number of Customers")
    plt.show()


def scatter_plot(df):
    x1=df["Income"]
    y1=df["Spending_Score"]
    plt.scatter(x1,y1)
    plt.title("Income vs Spending_Score")
    plt.xlabel("Income")
    plt.ylabel("Spending_Score")
    plt.show()

    x2=df["Membership_Years"]
    y2=df["Purchase_Frequency"]
    plt.scatter(x2,y2)
    plt.title("Membership_Years vs Purchase_Frequency")
    plt.xlabel("Membership_Years")
    plt.ylabel("Purchase_Frequency")
    plt.show()

    x3=df["Age"]
    y3=df["Spending_Score"]
    plt.scatter(x3,y3)
    plt.title("Age vs Spending_Score")
    plt.xlabel("Age")
    plt.ylabel("Spending_Score")
    plt.show()

    x4=df["Income"]
    y4=df["Last_Purchase_Amount"]
    plt.scatter(x4,y4)
    plt.title("Income vs Last_Purchase_Amount")
    plt.xlabel("Income")
    plt.ylabel("Last_Purchase_Amount")
    plt.show()




def segment_visualization(df):
   count=df["Segment"].value_counts()
   plt.bar(count.index,height=count.values)
   plt.title("Customer Count by Segment")
   plt.xlabel("Segment")
   plt.ylabel("Number of Customers")
   plt.show()
   
   income_bar=df.groupby("Segment")["Income"].mean()
   plt.bar(income_bar.index,height=income_bar.values)
   plt.title("Average Income by Segment")
   plt.xlabel("Segment")
   plt.ylabel("Average Income")
   plt.show()
   
   Last_Purchase_Amount_bar=df.groupby("Segment")["Last_Purchase_Amount"].mean()
   plt.bar(Last_Purchase_Amount_bar.index,height=Last_Purchase_Amount_bar.values)
   plt.title("Average Last_Purchase_Amount by Segment")
   plt.xlabel("Segment")
   plt.ylabel("Average Last_Purchase_Amount")
   plt.show()

   Purchase_Frequency_bar=df.groupby("Segment")["Purchase_Frequency"].mean()
   plt.bar(Purchase_Frequency_bar.index,Purchase_Frequency_bar.values)
   plt.title("Average Purchase_Frequency by Segment")
   plt.xlabel("Segment")
   plt.ylabel("Average Purchase_Frequency")
   plt.show()

   Age_bar=df.groupby("Segment")["Age"].mean()
   plt.bar(Age_bar.index,height=Age_bar.values)
   plt.title("Average Age by Segment")
   plt.xlabel("Segment")
   plt.ylabel("Average Age")
   plt.show()

   count2=df["Segment"].value_counts()
   plt.pie(count2.values,labels=count2.index,autopct="%1.1f%%")
   plt.title("Customer Distribution by Segment")
   plt.show()

