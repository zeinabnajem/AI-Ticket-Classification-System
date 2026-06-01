from sqlalchemy.orm import Session

from app.models.ticket_model import Ticket


def create_ticket(
        db: Session,
        text: str,
        prediction: str
):

    new_ticket = Ticket(
        text=text,
        category=prediction
    )

    db.add(new_ticket)

    db.commit()

    db.refresh(new_ticket)

    return new_ticket