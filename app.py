from flask import Flask, render_template
from detector import detect

app = Flask(__name__)

@app.route("/")
def home():
    data, normal, anomaly, net_status = detect()

    return render_template(
        "index.html",
        data=data,
        normal=normal,
        anomaly=anomaly,
        net_status=net_status
    )

if __name__ == "__main__":
    app.run(debug=True)