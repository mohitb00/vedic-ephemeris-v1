from datetime import datetime, timezone
from app.models import CalculationRequest
from app.services.vedic import calc_positions, calc_panchanga, calc_chart

def sample():
    return CalculationRequest(date_time=datetime(2026, 12, 7, 12, tzinfo=timezone.utc), latitude=28.6139, longitude=77.209)

def test_positions_return_nine_grahas():
    result=calc_positions(sample())
    assert len(result['bodies']) == 9
    assert {b['name'] for b in result['bodies']} == {'Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn','Rahu','Ketu'}
    assert all(0 <= b['longitude'] < 360 for b in result['bodies'])

def test_panchanga_has_five_limbs():
    result=calc_panchanga(sample())
    for key in ('tithi','vara','nakshatra','yoga','karana'):
        assert result[key]

def test_chart_has_ascendant_and_twelve_cusps():
    result=calc_chart(sample())
    assert result['ascendant']['rashi']
    assert len(result['cusps']) == 12
