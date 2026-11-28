
import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_excel("digital_footprint_dataset.xlsx")

# Calculate exposure score
df["Exposure_Score"] = (
    df["Public_Profile"] * 20 +
    df["Location_Shared"] * 25 +
    df["Personal_Info_Shared"] * 30 +
    (df["Daily_Social_Hours"] >= 4) * 10 +
    (df["Unknown_Links_Clicked"] >= 2) * 15
)

# Identify risk level
df["Risk_Level"] = df["Exposure_Score"].apply(
    lambda x: "Low" if x < 30 else "Medium" if x < 60 else "High")

# Generate Excel report
df.to_excel("digital_footprint_report.xlsx", index=False)
print(df[["User_Name", "Exposure_Score", "Risk_Level"]])
print("\nRisk Summary:\n", df["Risk_Level"].value_counts())

# Graph 1: Risk distribution
df["Risk_Level"].value_counts().plot(kind="bar", title="Risk Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Number of Users")
plt.tight_layout()
plt.savefig("risk_distribution.png")
plt.show()
plt.close()

# Graph 2: User exposure score
df.plot(x="User_Name", y="Exposure_Score", kind="bar", legend=False,
        title="User-wise Exposure Score")
plt.ylabel("Exposure Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("user_exposure_score.png")
plt.show()

print("\nDigital Footprint Report Generated!")
