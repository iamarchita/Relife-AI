♻️ ReLife AI – Sustainable Device Lifecycle Intelligence

An end-to-end Machine Learning and Analytics platform that predicts the optimal lifecycle decision for smartphones while estimating their sustainability impact.

📌 Project Overview

ReLife AI is an AI-powered decision support system designed to promote sustainable smartphone usage.

Based on a device's hardware specifications, the application predicts whether the device should be:
♻️ Reuse
🛠 Repair
🔄 Refurbish
📱 Replace

Unlike traditional classification models, ReLife AI also generates explainable insights, sustainability metrics, and business intelligence dashboards.
✨ Features
🤖 Machine Learning Recommendation Engine
Predicts:
Reuse
Repair
Refurbish
Replace

using an XGBoost Classification Model.
📊 Device Health Analytics
Calculates
⭐ Device Health Score
⏳ Remaining Useful Life
💰 Estimated Repair Cost
🧠 Explainable Recommendations

Automatically generates
->AI Recommendation
->Confidence Score
->Decision Explanation
->Recommended Action Plan

🌍 Sustainability Intelligence
Estimates
🌱 CO₂ Emissions Saved
💧 Water Conserved
♻️ Electronic Waste Prevented
🗄 Database Integration

Every prediction is automatically stored inside a MySQL Database.
📈 Power BI Dashboards
Interactive dashboards include
->Executive Dashboard
->Device Analytics Dashboard
->Sustainability Intelligence Dashboard
->Prediction Insights Dashboard

🛠 Tech Stack
->Programming
Python
->Machine Learning
XGBoost
Scikit-learn
NumPy
Pandas
->Backend
Flask
->Frontend
HTML
CSS
JavaScript (Fetch API)
->Database
MySQL
->Business Intelligence
Power BI

🧠 Machine Learning Pipeline
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Label Encoding
      │
      ▼
Min-Max Scaling
      │
      ▼
XGBoost Model
      │
      ▼
Prediction
      │
      ▼
Analytics Engine
      │
      ▼
Flask API
      │
      ▼
MySQL Database
      │
      ▼
Power BI Dashboards

📂 Project Structure
ReLife-AI/
│── api/
│     ├── app.py
│     └── utils/
│            ├── calculations.py
│            └── database.py
│
│── models/
│     ├── xgboost_model.pkl
│     ├── minmax_scaler.pkl
│     ├── label_encoder.pkl
│     ├── feature_columns.pkl
│     └── analytics_config.json
│
│── templates/
│     └── index.html
│
│── static/
│     ├── style.css
│     └── logo.png
│
│── dashboard/
│     └── ReLife AI.pbix
│
│── data/
│     └── Mobiles Dataset (2025).csv
│
├── requirements.txt
└── README.md

📊 Output Generated
The application provides
✅ Lifecycle Recommendation
✅ Confidence Score
✅ Device Health Score
✅ Remaining Useful Life
✅ Estimated Repair Cost
✅ Sustainability Impact
✅ AI Decision Explanation
✅ Action Plan
📈 Dashboards

Power BI dashboards provide insights into
->Device Health
->Recommendation Distribution
->Sustainability Metrics
->Brand Performance
->Repair Cost Trends
->Prediction History

🚀 Future Improvements
->User Authentication
->Cloud Deployment
->Real-time API Integration
->Mobile Responsive UI
->Device Image Upload
->LLM-based Explanation Generation
->Predictive Maintenance Analytics

