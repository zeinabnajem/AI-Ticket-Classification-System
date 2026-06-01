from pydantic import BaseModel


class TicketCreate(BaseModel):

    text: str


class TicketResponse(BaseModel):

    id: int

    text: str

    prediction: str

    class Config:

        from_attributes = True