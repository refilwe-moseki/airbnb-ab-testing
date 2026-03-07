Airbnb A/B Testing & Data Analysis

Project Overview

This project explores Airbnb Open Data to understand what factors influence listing engagement, measured using the number of reviews.  
The analysis focuses on pricing, room type, and availability, using exploratory data analysis (EDA) and simulated A/B testing.

The goal is to demonstrate a complete data science workflow:
- Data cleaning
- Exploratory data analysis
- Hypothesis testing
- Visualization
- Clear communication of insights and limitations


Tools & Technologies
- Python
- Pandas & NumPy
- Matplotlib & Seaborn
- SciPy (statistical testing)


Project Structure

airbnb-ab-testing/
│
├── ab_test.py # A/B testing logic and visualizations
├── insights.md # Written insights and interpretations
├── README.md # Project documentation
├── plots/ # Saved visualizations
│ ├── price_ab_test.png
│ ├── room_type_ab_test.png
│ └── availability_ab_test.png
└── .gitignore # Excludes large datasets


Analysis Summary

1. Price A/B Test
- Compared engagement between high-priced and low-priced listings.
- Result: No statistically significant difference in engagement.

2. Room Type A/B Test
- Compared pricing effects across entire homes, private rooms, shared rooms, and hotel rooms.
- Result: Pricing showed minimal impact across room types.

3. Availability A/B Test
- Compared listings with high availability vs low availability.
- Result: High availability listings had significantly higher engagement.

Visual results for all tests are saved in the `plots/` folder.


Visualizations
Each A/B test includes a visual comparison to support statistical results:
- Boxplots for price and availability tests
- Bar chart for room-type comparisons

These visuals help assess both statistical and practical significance.


Dataset Information
The project uses the Airbnb Open Data dataset.

Due to GitHub file size limitations, the cleaned dataset is not included in this repository.

You can download the original dataset from:
- https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data

After downloading, place the dataset locally and run `ab_test.py` to reproduce the analysis.

---

Limitations & Assumptions
- Engagement is approximated using the number of reviews.
- A/B tests are simulated on observational data (no random assignment).
- Median splits are used to define treatment and control groups.
- Results indicate correlation, not causation.


Key Takeaways
- Pricing alone does not strongly influence engagement.
- Room type does not significantly change price sensitivity.
- Availability is a strong driver of engagement.
- Clear hypothesis testing and visualization are critical for interpretation.



Author
Refilwe Moseki 
Aspiring Data Scientist | Data Science Intern  
GitHub: https://github.com/refilwe-moseki

