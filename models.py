from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field

class CalculationRequest(BaseModel):
    date_time: datetime
    latitude: float = Field(28.6139, ge=-90, le=90)
    longitude: float = Field(77.209, ge=-180, le=180)
    altitude: float = Field(0, ge=-500, le=10000)
    timezone: str | None = None
    ayanamsa: Literal['lahiri','raman','kp','fagan'] = 'lahiri'
    zodiac: Literal['sidereal','tropical'] = 'sidereal'
    node_type: Literal['mean','true'] = 'true'
    house_system: str = 'P'

class DashaRequest(BaseModel):
    birth_datetime: datetime
    moon_sidereal_longitude: float = Field(ge=0, lt=360)
    levels: int = Field(default=2, ge=1, le=3)

class ChartRequest(CalculationRequest):
    house_system: str = 'P'
