from pydantic import BaseModel
from datetime import date

class PolicyInput(BaseModel):
    dob: date
    gender: str
    sum_assured: float
    modal_premium: float
    premium_frequency: str
    pt: int
    ppt: int