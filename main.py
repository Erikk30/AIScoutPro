from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    with open('football_model_fastapi.pkl', 'rb') as f:
        model = pickle.load(f)
    print("Model berhasil dimuat!")
except FileNotFoundError:
    print("Error: Model belum ada. Jalankan train.py dulu!")

class PlayerInput(BaseModel):
    age: int
    overall: int
    potential: int
    wage_eur: float
    international_reputation: int
    shooting: float
    passing: float
    dribbling: float
    defending: float
    pace: float    
    physic: float  

@app.get("/")
def home():
    return {"message": "Server Ready!"}

@app.post("/predict")
def predict_price(data: PlayerInput):
    input_data = np.array([[
        data.age,
        data.overall,
        data.potential,
        data.wage_eur,
        data.international_reputation,
        data.shooting,
        data.passing,
        data.dribbling,
        data.defending,
        data.pace,   
        data.physic  
    ]])
    
    prediction = model.predict(input_data)[0]
    
    return {
        "status": "success",
        "predicted_value_eur": prediction
    }