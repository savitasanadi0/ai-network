import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle

data = {
    "packet_size": [100, 200, 150, 180, 220, 160, 140, 300, 250, 180],
    "protocol_num": [1, 1, 1, 2, 1, 1, 2, 1, 2, 1],  # ✅ FIXED NAME
    "rate": [2, 3, 2, 4, 3, 2, 3, 2, 4, 3]
}

df = pd.DataFrame(data)

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(df)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained successfully!")