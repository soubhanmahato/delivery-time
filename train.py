import pickle
class Delivery:
    def predict(self, distance, weight):
        time = 0.5 + (distance * 0.2) + (weight * 0.1)
        return time
model = Delivery()
file = open("delivery_model.pkl", "wb")
pickle.dump(model, file)
print("Model Saved")