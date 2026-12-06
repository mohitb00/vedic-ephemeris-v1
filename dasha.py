from datetime import datetime, timedelta, timezone

LORDS=['Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury']
YEARS={'Ketu':7,'Venus':20,'Sun':6,'Moon':10,'Mars':7,'Rahu':18,'Jupiter':16,'Saturn':19,'Mercury':17}
NAK_SPAN=360/27
YEAR_DAYS=365.25

def add_days(dt, days): return dt + timedelta(days=days)
def build_dasha(birth: datetime, moon_lon: float, levels: int=2):
    if birth.tzinfo is None: birth=birth.replace(tzinfo=timezone.utc)
    else: birth=birth.astimezone(timezone.utc)
    nak_index=int((moon_lon%360)/NAK_SPAN)
    lord_index=nak_index%9
    lord=LORDS[lord_index]
    fraction_elapsed=((moon_lon%NAK_SPAN)/NAK_SPAN)
    balance_years=YEARS[lord]*(1-fraction_elapsed)
    first_end=add_days(birth,balance_years*YEAR_DAYS)
    periods=[]
    cursor=birth
    for i in range(9):
        current=LORDS[(lord_index+i)%9]
        duration=balance_years if i==0 else YEARS[current]
        end=add_days(cursor,duration*YEAR_DAYS)
        item={'lord':current,'start':cursor.isoformat(),'end':end.isoformat(),'duration_years':duration}
        if levels>=2:
            sub=[]; subcursor=cursor
            start_idx=LORDS.index(current)
            for j in range(9):
                sublord=LORDS[(start_idx+j)%9]
                subyears=duration*YEARS[sublord]/120
                subend=add_days(subcursor,subyears*YEAR_DAYS)
                sub.append({'lord':sublord,'start':subcursor.isoformat(),'end':subend.isoformat(),'duration_years':subyears})
                subcursor=subend
            item['antardashas']=sub
        periods.append(item); cursor=end
    return {'system':'Vimshottari','birth_datetime':birth.isoformat(),'moon_nakshatra_index':nak_index,'birth_nakshatra_lord':lord,
            'nakshatra_elapsed_fraction':fraction_elapsed,'balance_at_birth_years':balance_years,'year_length_days':YEAR_DAYS,'mahadashas':periods,
            'note':'Uses a 365.25-day year and proportional Antardasha allocation. Confirm the chosen school’s year-length and boundary conventions before relying on timing professionally.'}
