airbnb-ab-test/insights.md

Exploratory Data Analysis (EDA) – Airbnb Listings

Project Context
This analysis explores Airbnb listing data to understand pricing behavior, engagement patterns, and availability trends.  
The insights from this EDA are used to motivate and design a simulated A/B test.


1. Price Distribution

[Price Distribution](outputs/plots/price_distribution.png)

Observations
- Listing prices are heavily right-skewed
- Most listings are priced below the mean
- A small number of high-priced listings create long tails

Insight
- The median price is a more reliable summary statistic than the mean
- Price variability suggests pricing may influence booking behavior



2. Reviews Analysis (Engagement Proxy)

![Reviews Distribution](outputs/plots/reviews_distribution.png)

Observations
- Most listings have few or zero reviews
- Engagement is concentrated in a small subset of listings
- Review counts are highly skewed

Insight
- Engagement is uneven across listings
- Number of reviews can serve as a proxy for booking activity


3. Availability Analysis

[Availability Distribution](outputs/plots/availability_distribution.png)

Observations
- Many listings have high availability throughout the year
- Some listings have very low availability

Insight
- High availability likely indicates fewer bookings
- Low availability suggests strong demand
- Availability can be used as an alternative engagement metric


4. Price vs Engagement Relationship

[Price vs Reviews](outputs/plots/price_vs_reviews.png)

Observations
- Lower-priced listings tend to have more reviews
- Higher-priced listings generally show lower engagement
- The relationship appears negative but not perfectly linear

Insight
- Pricing likely impacts user booking behavior
- This relationship supports using price as a treatment variable in an A/B test


5. Room Type Comparison

[Price by Room Type](outputs/plots/price_by_room_type.png)

Observations
- Entire homes/apartments have the highest average prices
- Private rooms are moderately priced
- Shared rooms are the most affordable option

Insight
- Room type strongly influences pricing
- Room type should be controlled or segmented in experiments


EDA Summary & Experiment Motivation

Key Takeaways
- Pricing varies significantly across listings
- Engagement is highly skewed and concentrated
- Lower prices are generally associated with higher engagement
- Room type and availability are important contextual factors

Conclusion
The EDA findings justify a price-based A/B test using engagement metrics such as number of reviews or availability as outcome variables.


Airbnb A/B Test Insights Report

This report summarizes the results of A/B tests on Airbnb listings, focusing on price, room type, and availability. The goal is to understand how these factors affect engagement (number of reviews).


1. Price A/B Test

Objective: Determine whether listing price (High vs Low) affects engagement.

Summary Statistics:

| Price Group | Count  | Mean Reviews | Median | Std Dev |
|------------|--------|--------------|--------|---------|
| High Price | 41737  | 27.64        | 7      | 49.37   |
| Low Price  | 41773  | 27.14        | 7      | 49.06   |

T-Test Results:
- T-statistic: -1.4540  
- P-value: 0.1459  

Key Insight: No statistically significant difference in engagement between high and low price listings. Price alone does not appear to influence reviews.

Visual:  
[Price A/B Test](plots/price_ab_test.png)

---

2. Room Type A/B Test

Objective: Assess whether engagement varies across room types and prices.

Summary Statistics:

| Room Type       | Low Price Mean | High Price Mean | P-Value |
|-----------------|----------------|----------------|---------|
| Private room    | 27.15          | 28.07          | 0.079   |
| Entire home/apt | 27.26          | 27.49          | 0.604   |
| Shared room     | 20.14          | 19.99          | 0.940   |
| Hotel room      | 112.05         | 61.68          | 0.165   |

Key Insight: Across all room types, price differences do not significantly affect engagement. Only hotel rooms show higher variation but not statistically significant.

Visual:
[Room Type A/B Test](plots/room_type_ab_test.png)


3. Availability A/B Test

Objective: Evaluate how listing availability impacts engagement.

Summary Statistics:

| Availability Group | Count  | Mean Reviews | Median | Std Dev |
|-------------------|--------|--------------|--------|---------|
| High Availability | 41664  | 33.26        | 10     | 56.07   |
| Low Availability  | 41846  | 21.54        | 6      | 40.43   |

T-Test Results: 
- T-statistic: -34.6447  
- P-value: 0.0000  

Key Insight: Listings with higher availability have significantly more engagement. Availability appears to be a strong factor for increasing reviews.

Visual:
[Availability A/B Test](plots/availability_ab_test.png)


4. Limitations & Assumptions

- Some data may still contain missing or inconsistent values.  
- Price, room type, and availability thresholds were defined based on median splits.  
- T-tests assume independent samples and approximate normality of review counts.  
- Observational dataset: correlation does not imply causation.  


Conclusion:

- Price has minimal effect on engagement.  
- Room type does not significantly alter engagement across prices.  
- Availability strongly influences engagement, suggesting it’s a key factor for hosts to consider.
