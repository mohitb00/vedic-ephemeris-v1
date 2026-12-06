from fastapi import APIRouter
from app.models import CalculationRequest, ChartRequest
from app.services.vedic import calc_positions, calc_chart
router=APIRouter(prefix='/api/v1/astronomy',tags=['Astronomy'])
@router.post('/positions')
def positions(req:CalculationRequest): return calc_positions(req)
@router.post('/chart')
def chart(req:ChartRequest): return calc_chart(req)
