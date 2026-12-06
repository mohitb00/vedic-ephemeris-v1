import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import astronomy, panchanga, dasha

app=FastAPI(title='Vedic Ephemeris API',version='0.1.0',description='Astronomical and Vedic Jyotish calculation service')
origins=[x.strip() for x in os.getenv('CORS_ORIGINS','http://localhost:3000').split(',') if x.strip()]
app.add_middleware(CORSMiddleware,allow_origins=origins,allow_credentials=True,allow_methods=['*'],allow_headers=['*'])
app.include_router(astronomy.router); app.include_router(panchanga.router); app.include_router(dasha.router)
@app.get('/health')
def health(): return {'status':'ok','service':'vedic-ephemeris-api','version':'0.1.0'}
