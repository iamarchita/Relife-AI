import mysql.connector

def get_connection():

    return mysql.connector.connect(

        host="localhost",

        user="root",

        password="1234",

        database="relife_ai"

    )
def save_prediction(ram_gb, battery_mah, processor_score, price_inr, device_age, total_camera_mp,
                     screen_inches, weight_g, recommendation, confidence, device_score, remaining_life,
                       repair_cost,co2_saved, water_saved, ewaste_saved):

    connection = get_connection()

    cursor = connection.cursor()

    query = """INSERT INTO predictions (ram_gb, battery_mah, processor_score, price_inr, device_age,
      total_camera_mp, screen_inches, weight_g, recommendation, confidence, device_score, remaining_life,
        repair_cost, co2_saved, water_saved, ewaste_saved)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

    values = ( ram_gb, battery_mah, processor_score, price_inr, device_age, total_camera_mp,
               screen_inches, weight_g, recommendation, confidence, device_score, remaining_life,
                 repair_cost, co2_saved, water_saved, ewaste_saved)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    connection.close()
