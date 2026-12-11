# Created and owned by Shoukhin.
"""Calculate a time-based SLO from an offline outage inventory."""
import argparse
from decimal import Decimal, InvalidOperation, localcontext
import json

def stamp(value):
    if type(value) is not int or not 0<=value<=10**15:
        raise ValueError("invalid timestamp")
    return value

def target(value):
    if type(value) not in (str,int,float):
        raise ValueError("invalid target percentage")
    raw=str(value)
    if len(raw)>100:
        raise ValueError("invalid target percentage")
    try:
        d=Decimal(raw)
    except InvalidOperation:
        raise ValueError("invalid target percentage") from None
    if not d.is_finite() or not 0<=d<=100 or d.as_tuple().exponent < -12:
        raise ValueError("target must be 0 to 100, with at most 12 decimal places")
    return d

def calculate(window_start,window_end,target_percent,outages):
    start,end=stamp(window_start),stamp(window_end)
    goal=target(target_percent)
    if end<=start or not isinstance(outages,list):
        raise ValueError("positive window and outage array required")
    intervals=[]
    for item in outages:
        if not isinstance(item,dict):
            raise ValueError("invalid outage")
        a,b=stamp(item.get("start")),stamp(item.get("end"))
        if b<=a:
            raise ValueError("outage must have positive duration")
        a,b=max(a,start),min(b,end)
        if a<b:
            intervals.append((a,b))
    merged=[]
    for a,b in sorted(intervals):
        if merged and a<=merged[-1][1]:
            merged[-1][1]=max(b,merged[-1][1])
        else:
            merged.append([a,b])
    duration=end-start
    down=sum(b-a for a,b in merged)
    with localcontext() as ctx:
        ctx.prec=50
        budget=Decimal(duration)*(100-goal)/100
        remaining=budget-down
        availability=Decimal(duration-down)*100/Decimal(duration)
        return {"window_seconds":duration,"downtime_seconds":down,
                "merged_outages":merged,"availability_percent":format(availability,".12f"),
                "error_budget_seconds":format(budget,"f"),
                "remaining_budget_seconds":format(remaining,"f"),"slo_met":remaining>=0}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("object required")
        r=calculate(x.get("window_start"),x.get("window_end"),x.get("target_percent"),x.get("outages"))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):
        p.error("invalid SLO window or outage inventory")
if __name__=="__main__":
    main()
