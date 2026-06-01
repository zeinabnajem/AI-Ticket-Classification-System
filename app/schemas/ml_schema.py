from pydantic import BaseModel

class PredictionRequest(BaseModel):
    ticket_text: str

class PredictionResponse(BaseModel):
    predicted_category: str    