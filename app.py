from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os
from utils.calculations import *
import pandas as pd
from utils.database import save_prediction
app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

# -----------------------------
# Load Model Files
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model = joblib.load(os.path.join(BASE_DIR, "models", "xgboost_model.pkl"))
label_encoder = joblib.load(os.path.join(BASE_DIR, "models", "label_encoder.pkl"))
feature_columns = joblib.load(os.path.join(BASE_DIR, "models", "feature_columns.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "models", "minmax_scaler.pkl"))
# -----------------------------
# Home Page
# -----------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Prediction
# -----------------------------

@app.route("/predict", methods=["POST"])
def predict():
     data = request.get_json()
     input_data = []
     for feature in feature_columns:
        value = float(data.get(feature))
        input_data.append(value)
     input_array = np.array([input_data])
     scaled_input = input_array.copy()
     scaled_input[:, :6] = scaler.transform(scaled_input[:, :6])
     print("\n===== INPUT RECEIVED =====")
     print(data)

     print("\n===== FEATURE ORDER =====")
     print(feature_columns)

     print("\n===== INPUT ARRAY =====")
     print(input_array)
     prediction = model.predict(scaled_input)
     recommendation = str(label_encoder.inverse_transform(prediction)[0])
     device_score = round(calculate_device_score(data["RAM_GB"],data["Battery_mAh"],data["Processor_Score"],
                                           data["Total_Camera_MP"],data["Device_Age"],data["Weight_g"]),1)
     
     remaining_life = round(calculate_remaining_life(device_score),1)

     repair_cost = round(calculate_repair_cost(data["Price_INR"],data["Device_Age"]))

     co2_saved = round(calculate_co2(data["Price_INR"],data["Processor_Score"],data["RAM_GB"],remaining_life),1)

     water_saved = round(calculate_water_saved(remaining_life))

     ewaste_saved = calculate_ewaste(data["Weight_g"])

     reasons = generate_reasons(recommendation,data["Battery_mAh"],data["Processor_Score"],data["Device_Age"],repair_cost,data["Price_INR"])

     action_plan = generate_action_plan(recommendation,remaining_life)

     confidence = round(float(np.max(model.predict_proba(scaled_input))*100),2)
     score = round(confidence)

     save_prediction( data["RAM_GB"],data["Battery_mAh"],data["Processor_Score"],data["Price_INR"],
                     data["Device_Age"],data["Total_Camera_MP"],data["Screen_Inches"],data["Weight_g"],
                     recommendation,confidence,device_score,remaining_life,repair_cost,co2_saved,
                     water_saved,ewaste_saved)
     import uuid
     request_id = str(uuid.uuid4())
     return jsonify({
    "Recommendation": recommendation,

    "Confidence": confidence,

    "DeviceScore": device_score,

    "RemainingLife": remaining_life,

    "RepairCost": repair_cost,

    "CO2Saved": co2_saved,

    "WaterSaved": water_saved,

    "EWasteSaved": ewaste_saved,

    "Reasons": reasons,

    "ActionPlan": action_plan

})


#except Exception as e:
#print("ERROR:", e)
import traceback
traceback.print_exc()
#return jsonify({"error": str(e)})



if __name__ == "__main__":
    app.run(debug=True)