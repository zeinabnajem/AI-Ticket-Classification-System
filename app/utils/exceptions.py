from fastapi import HTTPException

class PredictionError(HTTPException):
    def __init__(self, detail: str="Prediction failed"):
       super().__init__(status_code=500, detail=detail)