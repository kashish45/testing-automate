import pytest
from loan import app

@pytest.fixture
def client():
    return app.test_client()

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200 #404 405
    assert b"<h1>Welcome to the Loan API ACCOUNT!!!!</h1>" in response.data


def test_predict_million(client):
    data = {
        "Gender": "Male",
        "Married": "No",
        "ApplicantIncome": 5000,
        "LoanAmount": 10000000,
        "Credit_History": 1
    }

    response = client.post("/predict", json=data)
    assert response.status_code == 200
    assert response.json["loan_approval_status"] == "Rejected"

def test_predict_low_amount(client):
    data = {
        "Gender": "Male",
        "Married": "No",
        "ApplicantIncome": 5000,
        "LoanAmount": 100,
        "Credit_History": 1
    }

    response = client.post("/predict", json=data)
    assert response.status_code == 200
    assert response.json["loan_approval_status"] == "Approved"

# test bad credit, test get predict



# import requests
 
# def test_loan_calculation():
#     response = requests.post("http://localhost:5000/predict", json={})
