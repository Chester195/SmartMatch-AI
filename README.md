# SmartMatch AI

SmartMatch AI is a prototype web application that helps brands identify the best influencers for marketing campaigns using machine learning.

## Project Overview

Influencer marketing is widely used by brands, but selecting the right influencer is often based on superficial metrics such as follower count. This project addresses that problem by introducing a data-driven approach.

SmartMatch AI predicts expected engagement for influencer–campaign pairs and ranks influencers accordingly. It also compares AI-based recommendations with traditional follower-based selection.

---

## Key Features

- Campaign setup (category, goal, budget)
- AI-based influencer ranking
- Follower-based ranking comparison
- Predicted engagement scores
- Performance comparison dashboard
- Interactive web app using Streamlit

---

## How It Works

1. A user (brand) selects campaign parameters:
   - Campaign category
   - Campaign goal
   - Budget range

2. The system:
   - Loads influencer data
   - Generates a compatibility score (match_score)
   - Uses a trained machine learning model to predict engagement

3. The app outputs:
   - Top influencers recommended by AI
   - Top influencers based on followers
   - Comparison of average predicted performance

---

## Technologies Used

- Python
- Pandas (data manipulation)
- NumPy (numerical operations)
- Scikit-learn (machine learning)
- Streamlit (web app interface)

---

## Project Structure

AI_Project/

app.py                   # Streamlit application  
dataset.csv              # Synthetic dataset  
model_training.ipynb     # Model development and training  
requirements.txt         # Dependencies  
README.md                # Project documentation  
screenshots/             # App screenshots  

---

## Dataset

The dataset is synthetically generated to simulate influencer–campaign interactions.

### Features include:
- followers
- engagement_rate
- niche
- campaign_category
- campaign_goal
- budget_range
- match_score

### Target variable:
- engagement_result

The dataset reflects realistic relationships between influencer attributes and campaign compatibility.

---

## Machine Learning Model

- Model: Random Forest Regressor
- Task: Predict expected engagement
- Input: Influencer + campaign features
- Output: Predicted engagement score

---

## Evaluation

The model was evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

A baseline method (ranking by follower count) was also implemented for comparison.

Result: The AI model significantly outperforms the follower-based baseline.

---

## How to Run the Project

1. Install dependencies:

pip install -r requirements.txt

2. Run the app:

streamlit run app.py

3. Open in browser:

http://localhost:8501

---

## Purpose of the Project

This project demonstrates how AI can improve decision-making in influencer marketing by:

- Reducing reliance on superficial metrics
- Predicting campaign performance before execution
- Providing data-driven recommendations

---

## Limitations

- The dataset is synthetic (not real-world data)
- The model is trained on simulated relationships
- The app is a prototype, not a full marketplace platform

---

## Future Improvements

- Use real influencer data
- Add user authentication (brands/influencers)
- Implement persistent data storage (database)
- Improve recommendation logic (advanced matching)
- Expand UI/UX to resemble a full platform

---

## Author

Christian  
CECS 451 – AI Project