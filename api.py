# api.py
from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)
DB_FILE = "data/happiness_index.db"

def query_db(query, args=(), one=False):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(query, args)
    rows = cursor.fetchall()
    conn.close()
    return (rows[0] if rows else None) if one else rows

@app.route("/")
def home():
    return jsonify({"message": "Happiness Data API"})

@app.route("/happiness_index")
def get_countries():
    rows = query_db("""
        SELECT Country, 
        "LifeEvaluation(3yearaverage)", 
        ("DailyTimeSocialMediaUseHours" + "DailyTimeSpentUsingInternet(hrs)")/2 AS Digital_Intensity 
        FROM happiness_index 
        ORDER BY "LifeEvaluation(3yearaverage)" DESC 
        LIMIT 10
        """)
    
    result = [
        {
            "Country": r[0], 
            "LifeEvaluation(3yearaverage)": r[1],
            "Digital_Intensity": r[2]
            }
            for r in rows]
    
    return jsonify({
        "message": "Top 10 Happiest Countries and Digital Intensity"}, result)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
