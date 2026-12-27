"""Generate a 3D visualization of this profile's public contribution calendar.
No credentials, dependencies, fake activity, or private repository data.
"""
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
import re
import xml.etree.ElementTree as ET

USERNAME = "shakeel-Ahamed-A"
OUT = Path(__file__).resolve().parents[1] / "assets" / "contribution-lab.svg"
class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.labels = {}
        self.tip = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and {"data-date","data-level","id"} <= a.keys():
            self.cells[a["id"]] = (date.fromisoformat(a["data-date"]), int(a["data-level"]))
        if tag == "tool-tip" and a.get("for","").startswith("contribution-day-component"):
            self.tip = a["for"]
    def handle_data(self, data):
        if self.tip:
            self.labels[self.tip] = self.labels.get(self.tip,"") + data
    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tip = None

def get_calendar():
    req = Request("https://github.com/users/" + USERNAME + "/contributions",headers={"User-Agent":"Profile-calendar-visualizer/1.0"})
    with urlopen(req, timeout=30) as response:
        raw=response.read(2_000_000).decode("utf-8")
    p=CalendarParser()
    p.feed(raw)
    if not 350 <= len(p.cells) <= 380:
        raise RuntimeError("Unexpected GitHub calendar format; retaining previous chart")
    days={}
    for ident,(day,level) in p.cells.items():
        label=p.labels.get(ident,"").strip()
        if label.startswith("No contribution"):
            n=0
        else:
            match=re.match(r"([\d,]+) contributions? on ",label)
            if not match:
                raise RuntimeError("Missing contribution count for "+str(day))
            n=int(match.group(1).replace(",",""))
        if not 0 <= level <= 4 or (level==0 and n!=0) or day in days:
            raise RuntimeError("Inconsistent calendar data")
        days[day]=(level,n)
    return dict(sorted(days.items()))

def render(days):
    start=min(days); end=max(days); sunday=start-timedelta(days=(start.weekday()+1)%7)
    total=sum(n for _,n in days.values())
    active=sum(n>0 for _,n in days.values())
    colors=[("#22303A","#17232C","#344551"),("#244F4E","#193E40","#397777"),("#2F8077","#216259","#4AA799"),("#46BC9F","#268B7D","#88E4CB"),("#82E9CD","#40BDA6","#A5F6E2")]
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 335" width="1200" height="335" role="img" aria-labelledby="title desc">',
         '<title id="title">Public GitHub contribution lab: 3D calendar</title>',
         f'<desc id="desc">{total} public contributions on {active} active days, {start} to {end}. Heights represent GitHub contribution levels, not exact counts. Decorative animated signal and rover.</desc>',
         '<rect width="1200" height="335" rx="16" fill="#111B25"/><rect x="1" y="1" width="1198" height="333" rx="15" fill="none" stroke="#344452"/>',
         '<g font-family="Arial,Helvetica,sans-serif"><text x="40" y="42" fill="#E9F1F5" font-size="25" font-weight="bold">Contribution lab</text>',
         f'<text x="40" y="69" font-size="15" fill="#9AABB6">{start:%b %d, %Y} to {end:%b %d, %Y} / public GitHub calendar</text>',
         f'<text x="1160" y="45" font-size="24" font-weight="bold" fill="#83D4C1" text-anchor="end">{total} contributions</text>',
         f'<text x="1160" y="69" fill="#A8BBC4" text-anchor="end" font-size="15">{active} active days</text></g>']
    for day,(level,n) in days.items():
        off=(day-sunday).days; w,d=divmod(off,7)
        x=120+w*19-d*8.4; y=111+w*0.75+d*9.4
        height=4 if level==0 else 9+level*12
        top,side,front=colors[level]
        # Small angled blocks, ordered from back to front.
        out.append(f'<g><title>{day}: {n} contributions</title><path d="M{x:.1f} {y-height:.1f}l15 0 -7.5 8.2 -15 0z" fill="{top}"/><path d="M{x-7.5:.1f} {y-height+8.2:.1f}h15v{height}h-15z" fill="{front}"/><path d="M{x+15:.1f} {y-height:.1f}l-7.5 8.2v{height}l7.5 -8.2z" fill="{side}"/></g>')
    seen=set()
    for day in days:
        month=(day.year,day.month)
        if month in seen: continue
        seen.add(month); w=(day-sunday).days//7
        if w==0 and day.day>15: continue
        out.append(f'<text x="{120+w*19}" y="{205+w*.75:.1f}" font-family="Arial,sans-serif" fill="#8299A7" font-size="12">{day:%b}</text>')
    out.append('<path d="M40 271H1160" stroke="#354653"/><g font-family="Arial,sans-serif" font-size="13"><text x="40" y="302" fill="#91A3B1">Contribution intensity:</text>')
    for i,(top,_,_) in enumerate(colors):
        out.append(f'<rect x="{185+i*23}" y="288" width="17" height="17" rx="3" fill="{top}"/>')
    out.append('<text x="310" y="302" fill="#91A3B1">Low to high</text><text x="1160" y="302" fill="#91A3B1" text-anchor="end">Public data / levels 0–4</text></g></svg>')
    svg="\n".join(out)
    ET.fromstring(svg)
    return svg,total,active
if __name__=="__main__":
    data=get_calendar()
    svg,total,active=render(data)
    OUT.write_text(svg,encoding="utf-8")
    print(f"Validated {len(data)} days, {total} public contributions, {active} active days; wrote {OUT.name}")
