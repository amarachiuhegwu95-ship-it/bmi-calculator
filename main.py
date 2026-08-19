from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()


# Serve the BMI calculator webpage
@app.get("/")
def home():
    return FileResponse("index.html")


# Serve the BMI image
@app.get("/bmi-image.jpg")
def bmi_image():
    return FileResponse("bmi-image.jpg")


# BMI calculation API
@app.get("/api/calculate")
def calculate(weight: float, height: float):

    # Convert height from centimetres to metres
    height_m = height / 100

    # Calculate BMI
    bmi = weight / (height_m ** 2)

    # Determine BMI category
    if bmi < 18.5:
        category = "Underweight"

    elif bmi < 25:
        category = "Normal weight"

    elif bmi < 30:
        category = "Overweight"

    else:
        category = "Obese"

    return {
        "bmi": round(bmi, 2),
        "category": category
    }