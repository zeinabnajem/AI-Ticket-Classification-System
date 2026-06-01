from fastapi import APIRouter, Depends
from app.schemas.ml_schema import PredictionRequest, PredictionResponse
from app.services.ml_services import predict_ticket
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.services.ticket_services import create_ticket

router = APIRouter(prefix="/ml", tags=["ml"])

@router.post("/predict")
def predict(
    request: PredictionRequest,
    db: Session = Depends(get_db)
):

    # 1. Predict using ML model
    result = predict_ticket(request.ticket_text)

    # 2. Save to database
    saved_ticket = create_ticket(
        db=db,
        text=request.ticket_text,
        prediction=result
    )

    # 3. Return response
    return {
        "id": saved_ticket.id,
        "text": saved_ticket.text,
        "prediction": saved_ticket.category
    }