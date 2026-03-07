# A/B Testing: Airbnb Engagement Analysis

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# 1. Load cleaned data
# ----------------------------
df = pd.read_csv("cleaned-airbnb_data.csv")

# Keep required columns only
required_cols = ["price", "number of reviews", "room type", "availability 365"]
df = df[required_cols].dropna()

# ----------------------------
# 2. PRICE-BASED A/B TEST
# ----------------------------
median_price = df["price"].median()

df["price_group"] = np.where(
    df["price"] <= median_price,
    "Low Price",
    "High Price"
)

price_summary = df.groupby("price_group")["number of reviews"].agg(
    count="count",
    mean="mean",
    median="median",
    std="std"
)

print("\nPRICE A/B TEST SUMMARY\n")
print(price_summary)

low_price = df[df["price_group"] == "Low Price"]["number of reviews"]
high_price = df[df["price_group"] == "High Price"]["number of reviews"]

t_price, p_price = stats.ttest_ind(low_price, high_price, equal_var=False)

print(f"\nT-statistic: {t_price:.4f}")
print(f"P-value: {p_price:.4f}")

# Plot
price_summary["mean"].plot(kind="bar", title="Price A/B Test: Mean Engagement")
plt.ylabel("Mean Number of Reviews")
plt.tight_layout()
plt.savefig("outputs/plots/ab_price_engagement.png")
plt.close()

# ----------------------------
# 3. ROOM TYPE A/B TEST
# ----------------------------
print("\nROOM TYPE A/B TEST\n")

room_types = df["room type"].unique()

room_results = []

for room in room_types:
    subset = df[df["room type"] == room]
    median_room_price = subset["price"].median()

    subset = subset.copy()
    subset["group"] = np.where(
        subset["price"] <= median_room_price,
        "Low Price",
        "High Price"
    )

    low = subset[subset["group"] == "Low Price"]["number of reviews"]
    high = subset[subset["group"] == "High Price"]["number of reviews"]

    if len(low) > 30 and len(high) > 30:
        t_stat, p_val = stats.ttest_ind(low, high, equal_var=False)

        room_results.append({
            "room type": room,
            "low_price_mean": low.mean(),
            "high_price_mean": high.mean(),
            "p_value": p_val
        })

results_df = pd.DataFrame(room_results)
print(results_df)

# Plot
results_df.set_index("room type")[["low_price_mean", "high_price_mean"]].plot(
    kind="bar", title="Room Type A/B Test: Mean Engagement"
)
plt.ylabel("Mean Number of Reviews")
plt.tight_layout()
plt.savefig("outputs/plots/ab_room_type_engagement.png")
plt.close()

# ----------------------------
# 4. AVAILABILITY A/B TEST
# ----------------------------
median_avail = df["availability 365"].median()

df["availability 365"] = np.where(
    df["availability 365"] <= median_avail,
    "Low Availability",
    "High Availability"
)

avail_summary = df.groupby("availability 365")["number of reviews"].agg(
    count="count",
    mean="mean",
    median="median",
    std="std"
)

print("\nAVAILABILITY A/B TEST SUMMARY\n")
print(avail_summary)

low_avail = df[df["availability 365"] == "Low Availability"]["number of reviews"]
high_avail = df[df["availability 365"] == "High Availability"]["number of reviews"]

t_avail, p_avail = stats.ttest_ind(low_avail, high_avail, equal_var=False)

print(f"\nT-statistic: {t_avail:.4f}")
print(f"P-value: {p_avail:.4f}")

# Plot
avail_summary["mean"].plot(kind="bar", title="Availability A/B Test: Mean Engagement")
plt.ylabel("Mean Number of Reviews")
plt.tight_layout()
plt.savefig("outputs/plots/ab_availability_engagement.png")
plt.close()


# Price A/B Test visuals

plt.figure()
df.boxplot(
    column="number of reviews",
    by="price_group"
)

plt.title("Engagement by Price Group")
plt.suptitle("")  # removes auto title
plt.xlabel("Price Group")
plt.ylabel("Number of Reviews")

plt.savefig("plots/price_ab_test.png")
plt.close()

# ROOM TYPE A/B Test Visuals

import seaborn as sns
import matplotlib.pyplot as plt

# Melt results_df to long format
room_plot_melted = results_df.melt(
    id_vars="room type",
    value_vars=["low_price_mean", "high_price_mean"],
    var_name="price_group",
    value_name="mean_reviews"
)

plt.figure(figsize=(8,5))
sns.barplot(
    data=room_plot_melted,
    x="room type",
    y="mean_reviews",
    hue="price_group"
)
plt.xticks(rotation=30)
plt.ylabel("Mean Number of Reviews")
plt.title("Room Type Price Sensitivity")
plt.tight_layout()

# Save the plot
plt.savefig("plots/room_type_ab_test.png")
plt.close()



# Availability A/B testing Visuals

plt.figure()
df.boxplot(
    column="number of reviews",
    by="availability 365"
)

plt.title("Engagement by Availability")
plt.suptitle("")
plt.xlabel("Availability Group")
plt.ylabel("Number of Reviews")

plt.savefig("plots/availability_ab_test.png")
plt.close()
