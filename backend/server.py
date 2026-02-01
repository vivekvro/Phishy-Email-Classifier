from backend.predict import Predict
from fastapi import FastAPI,HTTPException
from fastapi.responses import JSONResponse
from pydantic import Field,BaseModel
from typing import Annotated

class EmailRequest(BaseModel):
    text: Annotated[str,Field(...,description="Enter Email here")]
app = FastAPI()

@app.get("/")
def return_main():
    return {"for section predict":"/predict"}
@app.post("/predict")
def return_prediction(text: EmailRequest):
    pred = Predict(text.text)
    return {"Email Type":pred}