from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
@app.route("/")
def home():
    return "Welcome to Crop Advisor!"
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    crop = data.get("crop", "")

    if crop.lower() == "rice":
        result = "Rice grows well in wet and humid conditions."
    elif crop.lower() == "wheat":
        result = "Wheat grows well in cool and dry climate."
    else:
        result = "Try crops like maize, pulses, or vegetables."

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)