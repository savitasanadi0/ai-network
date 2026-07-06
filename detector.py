import mysql.connector
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("model.pkl", "rb"))


def detect():
    # Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="P@ssw0rd",
        database="network_monitor"
    )

    # Read latest 50 packets
    df = pd.read_sql(
        "SELECT * FROM traffic ORDER BY id DESC LIMIT 50",
        conn
    )

    if df.empty:
        conn.close()
        return [], 0, 0, "Disconnected"

    # Convert protocol to numeric
    df["protocol_num"] = df["protocol"].apply(
        lambda x: 1 if "TCP" in str(x).upper() else 2
    )

    # Check if rate column exists
    if "rate" not in df.columns:
        df["rate"] = 0

    # Features for prediction
    X = df[["packet_size", "protocol_num", "rate"]]

    # Predict
    preds = model.predict(X)

    results = []
    normal = 0
    anomaly = 0

    for i in range(len(df)):
        row = df.iloc[i]

        status = "Normal"

        # ML prediction
        if preds[i] == -1:
            status = "Anomaly"

        # Additional rules
        if row["packet_size"] > 2500:
            status = "Anomaly"

        if row["rate"] > 15 and row["protocol_num"] == 2:
            status = "Anomaly"

        if status == "Anomaly":
            anomaly += 1
        else:
            normal += 1

        results.append({
            "size": row["packet_size"],
            "protocol": row["protocol"],
            "src": row["src_ip"],
            "dst": row["dst_ip"],
            "rate": row["rate"],
            "status": status
        })

    conn.close()

    return results[::-1], normal, anomaly, "Connected"