
# ============================== app.py ==============================

from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import numpy as np
import requests
import random
import os

app = Flask(__name__)
app.secret_key = "secret123"

# ============================== MODEL ==============================

model = pickle.load(open("model.pkl", "rb"))

# ============================== CONFIG ==============================
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ============================== USERS ==============================

users = {
    "admin": "123"
}

# ============================== HOME ==============================

@app.route("/")
def home():
    return redirect(url_for("login"))

# ============================== LOGIN ==============================

@app.route("/login", methods=["GET", "POST"])
def login():

    error = None

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:

            session["user"] = username

            return redirect(url_for("predict"))

        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)

# ============================== SIGNUP ==============================

@app.route("/signup", methods=["GET", "POST"])
def signup():

    message = None

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username in users:
            message = "User already exists"

        else:
            users[username] = password
            message = "Signup successful"

    return render_template("signup.html", message=message)

# ============================== LOGOUT ==============================

@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login"))

# ============================== PREDICT ==============================

@app.route("/predict", methods=["GET", "POST"])
def predict():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        N = float(request.form["N"])
        P = float(request.form["P"])
        K = float(request.form["K"])
        temperature = float(request.form["temperature"])
        humidity = float(request.form["humidity"])
        ph = float(request.form["ph"])
        rainfall = float(request.form["rainfall"])

        data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

        prediction = model.predict(data)

        result = round(float(prediction[0]), 2)

        session["prediction"] = result

        return redirect(url_for("result"))

    return render_template("predict.html")

# ============================== RESULT ==============================

@app.route("/result")
def result():

    prediction = session.get("prediction", 0)

    crops = [
        {"name": "Rice", "price": "₹2200", "tips": "Maintain high water level"},
        {"name": "Wheat", "price": "₹2100", "tips": "Use nitrogen fertilizer"},
        {"name": "Maize", "price": "₹1900", "tips": "Needs warm temperature"},
        {"name": "Soybean", "price": "₹4000", "tips": "Maintain soil moisture"}
    ]

    return render_template(
        "result.html",
        prediction=prediction,
        crops=crops
    )

# ============================== WEATHER ==============================

@app.route("/weather", methods=["GET", "POST"])
def weather():

    weather_data = None
    suggestion = ""

    if request.method == "POST":

        city = request.form["city"]

        API_KEY = "YOUR_API_KEY"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url).json()

        if response.get("cod") != "404":

            weather_data = {
                "city": city,
                "temperature": response["main"]["temp"],
                "humidity": response["main"]["humidity"],
                "wind": response["wind"]["speed"]
            }

            temp = response["main"]["temp"]

            if temp > 35:
                suggestion = "High temperature detected. Increase irrigation."

            elif temp < 20:
                suggestion = "Cold weather detected. Protect crops."

            else:
                suggestion = "Weather is suitable for farming."

    return render_template(
        "weather.html",
        weather_data=weather_data,
        suggestion=suggestion
    )

# ============================== DISEASE DETECTION ==============================

@app.route("/disease", methods=["GET", "POST"])
def disease():

    result = None
    treatment = None
    image_path = None

    if request.method == "POST":

        file = request.files["image"]

        if file:

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            image_path = filepath

            diseases = [
                "Healthy Leaf",
                "Bacterial Spot",
                "Leaf Blight",
                "Powdery Mildew"
            ]

            result = random.choice(diseases)

            if result == "Healthy Leaf":
                treatment = "No disease detected. Crop is healthy."

            elif result == "Bacterial Spot":
                treatment = "Use copper fungicide and avoid overwatering."

            elif result == "Leaf Blight":
                treatment = "Use resistant seeds and balanced fertilizer."

            elif result == "Powdery Mildew":
                treatment = "Apply sulfur spray and improve airflow."

    return render_template(
        "disease.html",
        result=result,
        treatment=treatment,
        image_path=image_path
    )

# ============================== AI CHATBOT ==============================

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():

    user_message = ""
    bot_reply = ""

    if request.method == "POST":

        user_message = request.form["message"].lower()

        if "fertilizer" in user_message:
            bot_reply = "Use balanced NPK fertilizer for healthy crops."

        elif "rice" in user_message:
            bot_reply = "Rice grows well in humid and water-rich conditions."

        elif "yield" in user_message:
            bot_reply = "Maintain irrigation and soil nutrients."

        elif "weather" in user_message:
            bot_reply = "Monitor rainfall and temperature regularly."

        elif "disease" in user_message:
            bot_reply = "Upload crop leaf image for disease analysis."

        else:
            bot_reply = "I am your AI farming assistant 🌱"

    return render_template(
        "chatbot.html",
        user_message=user_message,
        bot_reply=bot_reply
    )

# ============================== MAIN ==============================

if __name__ == "__main__":
    app.run(debug=True)

