from flask import Flask,request
import pickle
app = Flask(__name__)

with open('classifier.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route("/",methods=["GET"])  # decorator
def home():
    return "<h1>Welcome to the Loan API ACCOUNT!!!!</h1>"

@app.route("/predict", methods=["GET"])
def predict():
    
    return {"message": "This is the predict endpoint. Please provide loan details to get a prediction."}

@app.route("/predict", methods=["POST"])
def make_prediction():
    # Here you would typically process the incoming data and make a prediction
    # For demonstration purposes, we'll just return a dummy response
    data = request.get_json()  # Get the JSON data from the request

    if data['Gender'] == "Male":
        gender = 0
    else:
        gender = 1
    if data['Married'] == "No":
        married = 0
    else:
        married = 1
    input_features = [[gender, married, data['ApplicantIncome'], data['LoanAmount'], data['Credit_History']]]
    print(input_features)

    result = model.predict(input_features)
    if result[0] == 0:
        result = "Rejected"
    else:
        result = "Approved"

    return {'loan_approval_status': result}
    






if __name__ == "__main__":
    app.run(debug=True)   # all changes reflected immediately
