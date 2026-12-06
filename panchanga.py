from fastapi import APIRouter
from app.models import CalculationRequest
from app.services.vedic import calc_panchanga
router=APIRouter(prefix='/api/v1/panchanga',tags=['Panchanga'])
@router.post('/daily')
def daily(req:CalculationRequest): return calc_panchanga(req)
