import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# ----------------------------
# Page Title
# ----------------------------
st.title("SmartMatch AI")
st.subheader("Influencer Engagement Prediction and Ranking System")
st.write(
    "This prototype helps brands identify the best influencers for a campaign "
    "by predicting expected engagement and comparing AI-based recommendations "
    "against traditional follower-count selection."
)

# ----------------------------
# Load Dataset
# ----------------------------
data = pd.read_csv("dataset.csv")

# ----------------------------
# Prepare Training Data
# ----------------------------
X = data[[
    "followers",
    "engagement_rate",
    "niche",
    "campaign_category",
    "campaign_goal",
    "budget_range",
    "match_score"
]]

y = data["engagement_result"]

# Convert categorical columns into numeric columns
X = pd.get_dummies(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# Train Model
# ----------------------------
model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)

# ----------------------------
# Sidebar Inputs
# ----------------------------
st.sidebar.header("Campaign Setup")

campaign_category = st.sidebar.selectbox(
    "Campaign Category",
    ["beauty", "fitness", "food", "lifestyle", "tech"]
)

campaign_goal = st.sidebar.selectbox(
    "Campaign Goal",
    ["awareness", "conversion"]
)

budget_range = st.sidebar.selectbox(
    "Budget Range",
    ["low", "medium", "high"]
)

# ----------------------------
# Prepare Influencer Data
# ----------------------------
influencers = data[[
    "influencer_id",
    "followers",
    "engagement_rate",
    "niche"
]].drop_duplicates()

pred_input = influencers.copy()
pred_input["campaign_category"] = campaign_category
pred_input["campaign_goal"] = campaign_goal
pred_input["budget_range"] = budget_range

# Simple compatibility logic
pred_input["match_score"] = pred_input["niche"].apply(
    lambda x: 0.9 if x == campaign_category else 0.4
)

# Save influencer IDs
result_ids = pred_input["influencer_id"]

# Features for prediction
pred_features = pred_input[[
    "followers",
    "engagement_rate",
    "niche",
    "campaign_category",
    "campaign_goal",
    "budget_range",
    "match_score"
]]

pred_features = pd.get_dummies(pred_features)

# Align columns with training data
pred_features = pred_features.reindex(columns=X_train.columns, fill_value=0)

# ----------------------------
# Predict Engagement
# ----------------------------
pred_input["predicted_engagement"] = model.predict(pred_features)
pred_input["influencer_id"] = result_ids

# ----------------------------
# Rankings
# ----------------------------
top_ai = pred_input.sort_values(
    by="predicted_engagement", ascending=False
).head(10).copy()

top_followers = pred_input.sort_values(
    by="followers", ascending=False
).head(10).copy()

# Round values for cleaner display
top_ai["predicted_engagement"] = top_ai["predicted_engagement"].round(2)
top_followers["predicted_engagement"] = top_followers["predicted_engagement"].round(2)

# ----------------------------
# Show Results
# ----------------------------
st.header("Top Influencers Recommended by AI")
st.dataframe(
    top_ai[[
        "influencer_id",
        "followers",
        "engagement_rate",
        "niche",
        "predicted_engagement"
    ]]
)

st.header("Top Influencers by Followers")
st.dataframe(
    top_followers[[
        "influencer_id",
        "followers",
        "engagement_rate",
        "niche",
        "predicted_engagement"
    ]]
)

# ----------------------------
# Performance Comparison
# ----------------------------
avg_ai = top_ai["predicted_engagement"].mean()
avg_followers = top_followers["predicted_engagement"].mean()

st.header("Performance Comparison")
st.write(f"Average predicted engagement (AI ranking): **{avg_ai:.2f}**")
st.write(f"Average predicted engagement (Follower ranking): **{avg_followers:.2f}**")

if avg_ai > avg_followers:
    st.success("AI-based ranking performs better than follower-based selection for this campaign.")
else:
    st.warning("Follower-based selection performs similarly or better for this campaign.")