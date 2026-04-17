from fastapi import APIRouter
from app.schemas.policy import PolicyInput
from app.domain.services.validators import validate_policy
from app.domain.services.calculation_engine import CalculationEngine

router = APIRouter()
engine = CalculationEngine()

from fastapi import HTTPException

@router.post("/generate")
def generate(policy: PolicyInput):
    try:
        validate_policy(policy)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    result = engine.calculate(policy)

    return {
        "status": "success",
        "illustration": result
    }