from __future__ import annotations
from datetime import datetime, timezone, timedelta
import swisseph as swe

SIGNS = ['Mesha','Vrishabha','Mithuna','Karka','Simha','Kanya','Tula','Vrischika','Dhanu','Makara','Kumbha','Meena']
NAKSHATRAS = ['Ashwini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Shravana','Dhanishta','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati']
GRAHAS = [
    ('Sun','Surya',swe.SUN),('Moon','Chandra',swe.MOON),('Mars','Mangala',swe.MARS),
    ('Mercury','Budha',swe.MERCURY),('Jupiter','Guru',swe.JUPITER),('Venus','Shukra',swe.VENUS),
    ('Saturn','Shani',swe.SATURN)
]
AYANAMSA = {'lahiri':swe.SIDM_LAHIRI,'raman':swe.SIDM_RAMAN,'kp':swe.SIDM_KRISHNAMURTI,'fagan':swe.SIDM_FAGAN_BRADLEY}
SANSKRIT = {'Sun':'Surya','Moon':'Chandra','Mars':'Mangala','Mercury':'Budha','Jupiter':'Guru','Venus':'Shukra','Saturn':'Shani','Rahu':'Rahu','Ketu':'Ketu'}

def aware_utc(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        # Naive timestamps are interpreted as UTC. Clients should send an explicit offset.
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)

def julian_day(dt: datetime) -> float:
    u = aware_utc(dt)
    hour = u.hour + u.minute/60 + u.second/3600 + u.microsecond/3_600_000_000
    return swe.julday(u.year, u.month, u.day, hour, swe.GREG_CAL)

def configure(ayanamsa: str):
    swe.set_sid_mode(AYANAMSA.get(ayanamsa, swe.SIDM_LAHIRI))

def norm(x: float) -> float:
    return x % 360.0

def zodiac_details(longitude: float) -> dict:
    lon = norm(longitude)
    sign_index = int(lon // 30)
    within = lon % 30
    nak_span = 360 / 27
    nak_index = min(26, int(lon / nak_span))
    within_nak = lon - nak_index * nak_span
    pada = min(4, int(within_nak / (nak_span / 4)) + 1)
    return {'rashi':SIGNS[sign_index], 'sign_index':sign_index, 'degree_in_sign':within,
            'nakshatra':NAKSHATRAS[nak_index], 'nakshatra_index':nak_index, 'pada':pada,
            'longitude':lon}

def calc_positions(req) -> dict:
    configure(req.ayanamsa)
    jd = julian_day(req.date_time)
    flags = swe.FLG_SWIEPH | swe.FLG_SPEED
    if req.zodiac == 'sidereal': flags |= swe.FLG_SIDEREAL
    bodies=[]
    for name, sanskrit, planet in GRAHAS:
        xx, ret = swe.calc_ut(jd, planet, flags)
        lon, lat, dist, speed_lon, speed_lat, speed_dist = xx
        details = zodiac_details(lon)
        bodies.append({'name':name,'sanskrit':sanskrit,'longitude':norm(lon),'sidereal_longitude':norm(lon if req.zodiac=='sidereal' else lon-swe.get_ayanamsa_ut(jd)),
            'latitude':lat,'distance_au':dist,'speed':speed_lon,'retrograde':speed_lon < 0,
            'rashi':details['rashi'],'degree_in_sign':details['degree_in_sign'],'nakshatra':details['nakshatra'],'pada':details['pada'],
            'right_ascension':None,'declination':None})
    node_id = swe.TRUE_NODE if req.node_type == 'true' else swe.MEAN_NODE
    xx, ret = swe.calc_ut(jd, node_id, flags)
    rahu_lon, rahu_lat, rahu_dist, rahu_speed = xx[0],xx[1],xx[2],xx[3]
    for name,lon,lat,dist,speed in [('Rahu',rahu_lon,rahu_lat,rahu_dist,rahu_speed),('Ketu',norm(rahu_lon+180),-rahu_lat,rahu_dist,rahu_speed)]:
        details=zodiac_details(lon)
        bodies.append({'name':name,'sanskrit':SANSKRIT[name],'longitude':norm(lon),'sidereal_longitude':norm(lon if req.zodiac=='sidereal' else lon-swe.get_ayanamsa_ut(jd)),
            'latitude':lat,'distance_au':dist,'speed':speed,'retrograde':speed<0,'rashi':details['rashi'],'degree_in_sign':details['degree_in_sign'],
            'nakshatra':details['nakshatra'],'pada':details['pada'],'right_ascension':None,'declination':None})
    return {'julian_day_ut':jd,'utc_datetime':aware_utc(req.date_time).isoformat(),'ayanamsa':req.ayanamsa,'ayanamsa_degrees':swe.get_ayanamsa_ut(jd),
            'zodiac':req.zodiac,'node_type':req.node_type,'bodies':bodies}

def calc_chart(req) -> dict:
    configure(req.ayanamsa)
    jd=julian_day(req.date_time)
    flags=swe.FLG_SWIEPH | (swe.FLG_SIDEREAL if req.zodiac=='sidereal' else 0)
    hsys=(req.house_system or 'P')[0].encode('ascii')
    cusps, ascmc=swe.houses_ex(jd, req.latitude, req.longitude, hsys, flags)
    asc=norm(ascmc[0]); mc=norm(ascmc[1])
    positions=calc_positions(req)
    house_positions=[]
    for b in positions['bodies']:
        lon=b['longitude']
        # Assign to the house whose cusp interval contains the longitude.
        house=1
        for i in range(12):
            start=norm(cusps[i]); end=norm(cusps[(i+1)%12]); x=norm(lon)
            span=norm(end-start); offset=norm(x-start)
            if offset < span or abs(offset-span)<1e-8:
                house=i+1; break
        house_positions.append({**b,'house':house})
    return {'ascendant':{**zodiac_details(asc),'longitude':asc},'midheaven':{**zodiac_details(mc),'longitude':mc},
            'house_system':req.house_system,'cusps':[norm(x) for x in cusps], 'bodies':house_positions,
            'calculation':{k:v for k,v in positions.items() if k!='bodies'}}

def calc_panchanga(req) -> dict:
    # Panchanga Nakshatra is sidereal even when the user's general ephemeris view is tropical.
    sidereal_req = req.model_copy(update={'zodiac': 'sidereal'})
    positions=calc_positions(sidereal_req)
    sun=next(x for x in positions['bodies'] if x['name']=='Sun')['longitude']
    moon=next(x for x in positions['bodies'] if x['name']=='Moon')['longitude']
    diff=norm(moon-sun)
    tithi_num=int(diff//12)+1
    paksha='Shukla' if tithi_num<=15 else 'Krishna'
    tithi_in_paksha=((tithi_num-1)%15)+1
    tithi_names=['Pratipada','Dwitiya','Tritiya','Chaturthi','Panchami','Shashthi','Saptami','Ashtami','Navami','Dashami','Ekadashi','Dwadashi','Trayodashi','Chaturdashi','Purnima']
    tithi=tithi_names[tithi_in_paksha-1] if tithi_in_paksha<=15 else 'Amavasya'
    if tithi_num==30: tithi='Amavasya'
    nak=zodiac_details(moon)
    yoga_index=int(norm(sun+moon)//(360/27))
    yoga_names=['Vishkambha','Priti','Ayushman','Saubhagya','Shobhana','Atiganda','Sukarma','Dhriti','Shula','Ganda','Vriddhi','Dhruva','Vyaghata','Harshana','Vajra','Siddhi','Vyatipata','Variyana','Parigha','Shiva','Siddha','Sadhya','Shubha','Shukla','Brahma','Indra','Vaidhriti']
    karana_index=int(diff//6)
    fixed=['Kimstughna','Shakuni','Chatushpada','Naga']
    if karana_index==0: karana=fixed[0]
    elif karana_index>=57: karana=fixed[min(3,karana_index-57)]
    else: karana=['Bava','Balava','Kaulava','Taitila','Garaja','Vanija','Vishti'][(karana_index-1)%7]
    local_dt=req.date_time
    vara=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'][local_dt.weekday()]
    return {'tithi':f'{paksha} {tithi}','tithi_number':tithi_num,'vara':vara,'nakshatra':nak['nakshatra'],'pada':nak['pada'],
            'yoga':yoga_names[yoga_index],'karana':karana,'elongation_degrees':diff,
            'note':'Limb values are derived from the supplied instant. Sunrise-based civil-day assignment and regional Panchanga conventions are not yet applied.'}
