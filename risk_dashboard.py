import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the risk register CSV file
df = pd.read_csv("risk_register.csv")

# Step 2: Make sure Likelihood and Impact are numbers
df["Likelihood"] = pd.to_numeric(df["Likelihood"])
df["Impact"] = pd.to_numeric(df["Impact"])
df["Mitigation_Effectiveness"] = pd.to_numeric(df["Mitigation_Effectiveness"])

# Step 3: Calculate inherent risk score
df["Risk_Score"] = df["Likelihood"] * df["Impact"]

# Step 4: Calculate residual risk
df["Residual_Risk"] = df["Risk_Score"] * (1 - df["Mitigation_Effectiveness"])

# Step 5: Assign risk rating based on risk score
def assign_risk_rating(score):
    if score >= 20:
        return "Critical"
    elif score >= 12:
        return "High"
    elif score >= 6:
        return "Medium"
    else:
        return "Low"

df["Risk_Rating"] = df["Risk_Score"].apply(assign_risk_rating)

# Step 6: Save the updated risk register as an Excel file
df.to_excel("risk_register_scored.xlsx", index=False)

print("Risk scoring completed successfully.")
print(df[["Risk_ID", "Risk_Name", "Risk_Score", "Residual_Risk", "Risk_Rating"]])

# -------------------------------
# Chart 1: Risk Heat Map
# -------------------------------

heatmap_data = df.pivot_table(
    index="Impact",
    columns="Likelihood",
    values="Risk_Score",
    aggfunc="mean"
)

plt.figure(figsize=(8, 6))
sns.heatmap(heatmap_data, annot=True, cmap="YlOrRd")
plt.title("Risk Heat Map: Likelihood vs Impact")
plt.xlabel("Likelihood")
plt.ylabel("Impact")
plt.savefig("heatmap.png", bbox_inches="tight")
plt.close()

# -------------------------------
# Chart 2: Top 10 Risks Bar Chart
# -------------------------------

top_10 = df.sort_values(by="Risk_Score", ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top_10["Risk_Name"], top_10["Risk_Score"])
plt.xlabel("Risk Score")
plt.ylabel("Risk Name")
plt.title("Top 10 Risks by Risk Score")
plt.gca().invert_yaxis()
plt.savefig("top_10_risks.png", bbox_inches="tight")
plt.close()

# -------------------------------
# Chart 3: Risk by Category Pie Chart
# -------------------------------

category_counts = df["Category"].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(category_counts, labels=category_counts.index, autopct="%1.1f%%")
plt.title("Risk Distribution by Category")
plt.savefig("risk_by_category.png", bbox_inches="tight")
plt.close()

# -------------------------------
# Chart 4: Remediation Status Chart
# -------------------------------

status_counts = df["Status"].value_counts()

plt.figure(figsize=(8, 6))
plt.bar(status_counts.index, status_counts.values)
plt.xlabel("Status")
plt.ylabel("Number of Risks")
plt.title("Remediation Status")
plt.savefig("remediation_status.png", bbox_inches="tight")
plt.close()

print("Charts created successfully.")
print("Files created: heatmap.png, top_10_risks.png, risk_by_category.png, remediation_status.png")