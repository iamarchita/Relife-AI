import math
import json
import os
# ----------------------------
# Device Health Score
# ----------------------------

def calculate_device_score(
    ram,
    battery,
    processor,
    camera,
    age,
    weight
):

    ram_score = normalize(ram, "RAM_GB")

    battery_score = normalize(battery, "Battery_mAh")

    processor_score = normalize(processor, "Processor_Score")

    camera_score = normalize(camera, "Total_Camera_MP")

    age_score = 100 - normalize(age, "Device_Age")

    weight_score = 100 - normalize(weight, "Weight_g")

    score = (0.15 * ram_score +0.25 * battery_score +0.25 * processor_score +0.10 * camera_score +
            0.20 * age_score +0.05 * weight_score)

    return round(max(0, min(score, 100)), 1)


# ----------------------------
# Remaining Life
# ----------------------------

def calculate_remaining_life(score):

    remaining = (score / 100) * 5

    return round(remaining,1)


# ----------------------------
# Repair Cost
# ----------------------------

def calculate_repair_cost(price, age):

    repair_factor = 0.05 + (age * 0.03)

    repair_cost = price * repair_factor

    return round(repair_cost)


# ----------------------------
# Manufacturing CO2
# ----------------------------

def calculate_co2(price, processor, ram, remaining_life):

    if price < 20000:
        base = 50

    elif price < 50000:
        base = 65

    else:
        base = 85

    processor_bonus = normalize(processor,"Processor_Score") / 100 * 5
    ram_bonus = normalize(ram,"RAM_GB") / 100 * 3
    bonus = processor_bonus + ram_bonus

    co2 = (base + bonus) * (remaining_life / 5)

    return round(co2, 1)


# ----------------------------
# Water Saved
# ----------------------------

def calculate_water_saved(remaining_life):

    base_water = 13000

    water = base_water * (remaining_life / 5)

    return int(water)


# ----------------------------
# E-Waste
# ----------------------------

def calculate_ewaste(weight):

    return round(weight / 1000,3)


# ----------------------------
# AI Reasons
# ----------------------------

def generate_reasons(recommendation,battery,processor,age,repair_cost, price):

    reasons=[]

    if battery >= ANALYTICS_CONFIG["Battery_mAh"]["max"] * 0.70:
        reasons.append("Battery capacity remains strong.")
    else:
        reasons.append("Battery capacity has declined.")

    if processor >= ANALYTICS_CONFIG["Processor_Score"]["max"] * 0.65:
        reasons.append("Processor performance is above average.")
    else:
        reasons.append("Processor performance is becoming outdated.")

    if age <= 2:
        reasons.append("Device is relatively new.")
    elif age <= 5:
        reasons.append("Device has moderate usage.")
    else:
       reasons.append("Device has been used for several years.")

    if repair_cost < price * 0.20:
        reasons.append("Repair cost is significantly lower than replacement.")
    else:
        reasons.append("Repair cost is relatively high.")

    # Recommendation-specific explanation
    if recommendation == "Reuse":
        reasons.append("Overall device condition is suitable for continued usage.")

    elif recommendation == "Repair":
        reasons.append("Repairing the device is more economical than replacing it.")

    elif recommendation == "Refurbish":
        reasons.append("Refurbishment can restore usability and extend the device lifecycle.")

    elif recommendation == "Replace":
        reasons.append("Overall device condition indicates replacement is the better long-term option.")

    return reasons


# ----------------------------
# Action Plan
# ----------------------------

def generate_action_plan(recommendation, remaining_life):

    if recommendation == "Reuse":

        return (
            f"Continue using this device for approximately {remaining_life} more years. "
            "Maintain battery health, keep software updated, and consider replacing the battery if performance declines."
        )

    elif recommendation == "Repair":

        return (
            "Repair the faulty components such as the battery, display, or charging port. "
            "The estimated repair cost is reasonable and repairing the device can significantly extend its usable life."
        )

    elif recommendation == "Refurbish":

        return (
            "Refurbish the device by replacing worn-out components and performing a complete system reset. "
            "After refurbishment, the device can be reused personally, resold, or donated for extended use."
        )

    elif recommendation == "Replace":

        return (
            "Consider replacing this device with a newer and more energy-efficient model. "
            "Before disposal, back up your data and hand over the old device to an authorized e-waste recycler or trade-in program."
        )

    else:

        return "No recommendation available."
    
    


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

with open(
    os.path.join(BASE_DIR, "models", "analytics_config.json"),
    "r"
) as f:

    ANALYTICS_CONFIG = json.load(f)

def normalize(value, feature):

    minimum = ANALYTICS_CONFIG[feature]["min"]

    maximum = ANALYTICS_CONFIG[feature]["max"]

    if maximum == minimum:
        return 0

    return ((value - minimum) / (maximum - minimum)) * 100