from flask import Flask

app=Flask(__name__) #master variable

@app.route("/") #decorator
def home():
    return "Hello World"

@app.route("/ping")
def ping():
    return {"message":"why are you pinging me?"}


#dummy commit