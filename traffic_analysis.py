import pandas as pd

# 1. Dataset Load Karna (Dummy Data for Demo)
print("Loading Web Traffic Data...")
data = {
    'VisitorID': [101, 102, 103, 104, 105, 106],
    'Page_Visited': ['Home', 'Products', 'Home', 'Blog', 'Products', 'Checkout'],
    'Session_Duration_Seconds': [120, 45, 300, 15, 180, 10],
    'Bounced': ['No', 'Yes', 'No', 'Yes', 'No', 'Yes'] # Yes matlab user drop-off ho gaya
}
df = pd.DataFrame(data)

# Data Overview
print("\n--- Traffic Data Overview ---")
print(df)

# 2. Key Metric: Page Views
print("\n--- Total Page Views ---")
page_views = df['Page_Visited'].value_counts()
print(page_views)

# 3. Key Metric: Session Duration
print("\n--- Average Session Duration ---")
avg_duration = df['Session_Duration_Seconds'].mean()
print(f"Average time spent on website: {avg_duration} seconds")

# 4. Key Metric: Drop-off Points (Bounce Rate)
print("\n--- Drop-off Points Analysis ---")
total_visitors = df.shape[0]
bounced_visitors = df[df['Bounced'] == 'Yes'].shape[0]
bounce_rate = (bounced_visitors / total_visitors) * 100

print(f"Total Visitors: {total_visitors}")
print(f"Visitors who dropped off early: {bounced_visitors}")
print(f"Overall Bounce Rate: {bounce_rate:.2f}%")

print("\nInsight: Pages with high drop-offs need better content to improve engagement.")
print("\nWeb Traffic Analysis Complete!")
