# ==========================================
# MARKETING FUNNEL & CONVERSION ANALYSIS
# Professional Version
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------
# 1️⃣ LOAD DATA
# ------------------------------------------
df = pd.read_csv("marketing_funnel_dataset.csv")

# ------------------------------------------
# 2️⃣ KPI CALCULATIONS
# ------------------------------------------
total_visitors = df["Visitors"].sum()
total_customers = df["Customers"].sum()
total_cost = df["MarketingCost"].sum()

conversion_rate = (total_customers / total_visitors) * 100
cpa = total_cost / total_customers

print("\n========== KEY PERFORMANCE INDICATORS ==========")
print(f"Total Visitors: {total_visitors:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Overall Conversion Rate: {conversion_rate:.2f}%")
print(f"Cost Per Acquisition (CPA): ₹{cpa:.2f}")

# ------------------------------------------
# 3️⃣ FUNNEL VISUAL (Horizontal Style)
# ------------------------------------------
stages = ["Visitors", "Leads", "Qualified", "Opportunities", "Customers"]
values = [
    df["Visitors"].sum(),
    df["Leads"].sum(),
    df["Qualified"].sum(),
    df["Opportunities"].sum(),
    df["Customers"].sum()
]

plt.figure(figsize=(8,5))
bars = plt.barh(stages, values, color=["#4CAF50","#2196F3","#FFC107","#FF5722","#9C27B0"])
plt.title("Marketing Funnel Overview", fontsize=14)
plt.xlabel("Count")

for bar in bars:
    plt.text(bar.get_width(), bar.get_y() + bar.get_height()/2,
             f'{int(bar.get_width()):,}',
             va='center')

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# ------------------------------------------
# 4️⃣ CHANNEL PERFORMANCE
# ------------------------------------------
channel_data = df.groupby("Channel").sum()

plt.figure(figsize=(8,5))
bars = plt.bar(channel_data.index, channel_data["Customers"],
               color="#03A9F4")

plt.title("Customers Acquired by Channel", fontsize=14)
plt.ylabel("Customers")
plt.xticks(rotation=45)

for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height(),
             int(bar.get_height()),
             ha='center', va='bottom')

plt.tight_layout()
plt.show()

# ------------------------------------------
# 5️⃣ CHANNEL CONVERSION RATE
# ------------------------------------------
channel_data["Conversion_%"] = (
    channel_data["Customers"] / channel_data["Visitors"]
) * 100

plt.figure(figsize=(8,5))
bars = plt.bar(channel_data.index,
               channel_data["Conversion_%"],
               color="#8BC34A")

plt.title("Conversion Rate by Channel (%)", fontsize=14)
plt.ylabel("Conversion %")
plt.xticks(rotation=45)

for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height(),
             f"{bar.get_height():.1f}%",
             ha='center', va='bottom')

plt.tight_layout()
plt.show()

# ------------------------------------------
# 6️⃣ MONTHLY TREND
# ------------------------------------------
monthly = df.groupby("Date")["Customers"].sum()

plt.figure(figsize=(8,5))
plt.plot(monthly.index, monthly.values,
         marker='o', linestyle='-', color="#E91E63")

plt.title("Monthly Customer Growth Trend", fontsize=14)
plt.ylabel("Customers")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ------------------------------------------
# 7️⃣ DROP-OFF ANALYSIS
# ------------------------------------------
drop_off = total_visitors - total_customers

print("\n========== DROP-OFF ANALYSIS ==========")
print(f"Total Drop-Off (Visitors → Customers): {drop_off:,}")
print("Major drop-off occurs between initial visit and final purchase stage.")
print("\nANALYSIS COMPLETE ✅")
