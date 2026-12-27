import json, os, urllib.request, html
from pathlib import Path

query = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount date}}}}}}"""
req=urllib.request.Request("https://api.github.com/graphql",data=json.dumps({"query":query,"variables":{"login":"limannbk"}}).encode(),headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"Content-Type":"application/json","User-Agent":"jade-ronin-profile"})
with urllib.request.urlopen(req,timeout=30) as response:
    data=json.load(response)
if data.get("errors"):
    raise RuntimeError(data["errors"])
weeks=data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
colors=["#17251e","#214c35","#326b48","#479b6c","#9dceaa"]
cells=[]
for x,week in enumerate(weeks):
    for y,day in enumerate(week["contributionDays"]):
        n=day["contributionCount"]
        level=0 if n==0 else 1 if n<3 else 2 if n<6 else 3 if n<12 else 4
        cells.append(f'<rect x="{20+x*16}" y="{42+y*16}" width="12" height="12" rx="3" fill="{colors[level]}"><title>{html.escape(day["date"])}: {n} contributions</title></rect>')
w=40+len(weeks)*16
right=w-26
path=f"M 20 48 H {right} Q {right+12} 48 {right+12} 56 Q {right+12} 64 {right} 64 H 20 Q 8 64 8 72 Q 8 80 20 80 H {right} Q {right+12} 80 {right+12} 88 Q {right+12} 96 {right} 96 H 20 Q 8 96 8 104 Q 8 112 20 112 H {right} Q {right+12} 112 {right+12} 120 Q {right+12} 128 {right} 128 H 20 Q 8 128 8 136 Q 8 144 20 144 H {right} Q {right+16} 144 {right+16} 160 H 20 Q 4 160 4 104 V 64 Q 4 48 20 48 Z"
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="190" viewBox="0 0 {w} 190"><title>Emerald dragon over public GitHub contributions</title><rect width="100%" height="100%" rx="8" fill="#080d0b"/><text x="20" y="25" fill="#9dceaa" font-family="Georgia,serif" font-size="14" letter-spacing="3">EMERALD DRAGON</text>',*cells]
for i in range(15,0,-1):
    radius=2.0+(15-i)*.25
    parts.append(f'<g><circle r="{radius}" fill="#479b6c" stroke="#9dceaa" stroke-width=".7"/><animateMotion path="{path}" dur="48s" begin="-{48-i*.12}s" repeatCount="indefinite" rotate="auto"/></g>')
parts.append(f'<g><path d="M-9 -4 L-15 -12 -5 -8 0 -5 5 -11 6 -4 14 -1 10 5 2 6 -4 3 -10 7 Z" fill="#9dceaa" stroke="#214c35"/><path d="M-3 -3 L3 -1 0 1Z" fill="#080d0b"/><path d="M9 2 Q18 8 22 3 M9 -1 Q18 -8 22 -5" fill="none" stroke="#9dceaa" stroke-width="1"/><animateMotion path="{path}" dur="48s" repeatCount="indefinite" rotate="auto"/></g><text x="20" y="181" fill="#79a98b" font-family="monospace" font-size="10">PUBLIC CONTRIBUTIONS / THE PATH CONTINUES</text></svg>')
Path("assets/dragon.svg").write_text("".join(parts),encoding="utf-8")
