import requests

url = "http://127.0.0.1:5000/predict"
payload = {
        "Gender": "Male",
        "Married": "Unmarried",
        "ApplicantIncome": 20,
        "LoanAmount": 200,
        "Credit_History": 1
    }


response = requests.post(url, json=payload)

print(response.status_code)  # e.g., 200
print(response.json())       # Parses the JSON response into a dictionary