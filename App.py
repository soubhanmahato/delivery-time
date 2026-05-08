from flask import Flask, request, jsonify
import pickle
app = Flask(__name__)
class Delivery:
    def predict(self, distance, weight):
        time = 0.5 + (distance * 0.2) + (weight * 0.1)
        return time
file = open("delivery_model.pkl", "rb")
model = pickle.load(file)
@app.route('/')
def home():
    return "Flask App is Running"
@app.route('/predict')
def predict():

    distance = 10
    weight = 5

    result = model.predict(distance, weight)

    return jsonify({
        "Estimated Time": result
    })

if __name__ == "__main__":
    app.run(debug=True)