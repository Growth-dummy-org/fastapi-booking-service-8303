from pydantic import BaseModel


class Booking(BaseModel):
    id: int
    name: str
    done: bool = False
    rating: str | None = None
