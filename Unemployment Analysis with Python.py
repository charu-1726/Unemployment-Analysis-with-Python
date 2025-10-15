import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv(r"C:\Unemployment in India.csv")

print("\n===== FIRST 5 ROWS =====")
print(data.head())

print("\n===== DATA INFO =====")
print(data.info())

print("\n===== NULL VALUES =====")
print(data.isnull().sum())

print("\n===== BASIC STATS =====")
print(data.describe())

data.columns = ["Region", "Date", "Frequency", "Estimated Unemployment Rate (%)","Estimated Employed", "Estimated Labour Participation Rate (%)", "Area"]

data['Date'] = pd.to_datetime(data['Date'])

print("\n===== AFTER CLEANING - NULL CHECK =====")
print(data.isnull().sum())

plt.figure(figsize=(7,5))
sns.barplot(x="Area", y="Estimated Unemployment Rate (%)", data=data, estimator=np.mean, ci=None)
plt.title("Average Unemployment Rate by Area Type")
plt.xlabel("Area Type")
plt.ylabel("Unemployment Rate (%)")
plt.show()

plt.figure(figsize=(12,6))
sns.lineplot(x="Date", y="Estimated Unemployment Rate (%)", data=data, hue="Area")
plt.title("Unemployment Rate Over Time (Urban vs Rural)")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.legend(title="Area Type")
plt.show()

plt.figure(figsize=(12,6))
sns.barplot(x="Region", y="Estimated Unemployment Rate (%)", data=data, estimator=np.mean, ci=None)
plt.xticks(rotation=90)
plt.title("Average Unemployment Rate by Region (State)")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(data[["Estimated Unemployment Rate (%)", "Estimated Employed", "Estimated Labour Participation Rate (%)"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("\n===== INSIGHTS =====")
print("1 The unemployment rate sharply increased during early COVID-19 months (2020).")
print("2 Urban areas generally show higher unemployment rates compared to rural.")
print("3 Some states (like Delhi, Haryana, Jharkhand) show higher unemployment than others.")
print("4 Labour participation rate is inversely correlated with unemployment rate.")

data.to_csv("Cleaned_Unemployment_Data.csv", index=False)
print("\n Cleaned data saved as 'Cleaned_Unemployment_Data.csv'")

print("\n ANALYSIS COMPLETED SUCCESSFULLY!")

