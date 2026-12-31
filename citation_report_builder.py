import json
def build_report(title,claims,sources):
    if not claims: raise ValueError("no claims")
    src={s["id"]:s for s in sources}; lines=[f"# {title}",""]; uncited=[]; used=[]
    for c in claims:
        cites=[i for i in c.get("sources",[]) if i in src]
        if not cites: uncited.append(c["text"])
        for i in cites:
            if i not in used: used.append(i)
        suffix="".join(f"[{used.index(i)+1}]" for i in cites)
        lines.append(f"- {c['text']}{suffix}")
    lines+=["","## Sources"]
    for n,i in enumerate(used,1): lines.append(f"{n}. {src[i]['title']} — {src[i]['url']}")
    coverage=round((len(claims)-len(uncited))/len(claims),3)
    return {"markdown":"\n".join(lines),"coverage":coverage,"uncited":uncited,
            "audit":[f"{len(used)} sources cited",f"coverage={coverage}"]}
def publish(report,approved=False):
    if not approved: return {"status":"pending_approval","audit":["publish blocked: approval required"]}
    if report["uncited"]: return {"status":"blocked_uncited","uncited":report["uncited"]}
    return {"status":"published","audit":["approved by user"]}
def run_demo():
    r=build_report("Deep sleep notes",
      [{"text":"Deep sleep current is in microamps","sources":["s1"]},
       {"text":"Wake sources include timer and GPIO","sources":["s1","s2"]},
       {"text":"It definitely lasts a year","sources":[]}],
      [{"id":"s1","title":"ESP32 datasheet (mock)","url":"mock://datasheet"},
       {"id":"s2","title":"Wakeup guide (mock)","url":"mock://guide"}])
    return r["markdown"]+"\n\n"+json.dumps({"coverage":r["coverage"],"uncited":r["uncited"],
      "publish":publish(r),"audit":r["audit"]},indent=2)
