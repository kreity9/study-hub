import json,re,sys,xml.etree.ElementTree as ET
errs=[]
def e(m): errs.append(m)
import os
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','llm.content.json'); print('loading',os.path.abspath(SRC))
try: d=json.load(open(SRC))
except Exception as x: print("INVALID JSON",x); sys.exit(1)
M={1:"contextwindow",2:"tokenizer",3:"nextword",4:"attention",5:"temperature",6:"evals",7:"rag",8:"agentloop"}
mods=d["modules"]
if len(mods)!=8: e("need 8 modules")
if sum(m["minutes"] for m in mods)!=240: e("minutes != 240")
if not d.get("research",{}).get("sources"): e("no sources")
for s in d["research"]["sources"]:
    if s["label"] not in("VERIFIED","REPORTED"): e("bad label")
ACTS=json.load(open(SRC.replace("content","activities"))); FACTS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"facts")
def new(m): return "idea" in m["lesson"][0]
def words(x):   # every piece of text inside a part
    if isinstance(x,str): return [x]
    return [t for v in (x.values() if isinstance(x,dict) else x if isinstance(x,list) else []) for t in words(v)]
def story(m):   # one line of text per decision, for the near-copy check. Old stories have "situation", new ones have five full decisions
    return [x["happened"]+" "+x["options"][x["answer"]]["t"] if "happened" in x else x["situation"]+" "+next(o["text"] for o in x["options"] if o["best"]) for x in m["scenario"]["steps"]]
def check_story(sc,p,root):   # a new story: five decisions, each with what happened, what you see, what is needed, three choices that each explain themselves
    if len(sc["steps"])!=5: e(p+"scenario needs 5 decisions")
    if not isinstance(sc["setup"],list) or not sc.get("end"): e(p+"scenario setup or end")
    pics=[sc.get("picture")]+[x.get("picture") for x in sc["steps"]]
    if not pics[0] and not all(pics[1:]): e(p+"scenario has no picture")
    for pc in pics:
        for f in (pc and [pc["src"]]+([pc["above"]] if pc.get("above") else [])) or []:
            if not os.path.exists(os.path.join(root,f)): e(p+"scenario picture missing "+f)
        if pc and len(pc.get("alt",""))<30: e(p+"scenario picture needs a description")
    for k,x in enumerate(sc["steps"]):
        q=p+f"decision {k+1}: "
        for f in("happened","see","need","ask"):
            if not x.get(f): e(q+"missing "+f)
        L=[len(o["t"]) for o in x["options"]]
        if len(L)!=3 or not 0<=x["answer"]<3: e(q+"choices")
        if any(len(o.get("why",""))<40 for o in x["options"]): e(q+"a choice has no real explanation")
        if max(L)>1.25*min(L): e(q+f"choices are not about the same length {L}")
def check_new(m,p):
    ids=[c["id"] for c in m["lesson"]]
    for c in m["lesson"]:
        q=p+c["id"]+": "
        for k in("idea","terms","picture","example","mistake","turn","cue"):
            if not c.get(k): e(q+"missing "+k)
        t=c["turn"]
        if not 0<=t["answer"]<len(t["options"]) or any(not o.get("why") for o in t["options"]): e(q+"turn")
        for x in c["idea"]:
            for y in x.split(". "):
                if len(y.split())>24: e(q+"long sentence: "+y)
    if not os.path.exists(os.path.join(os.path.dirname(SRC),"..",m["picture"]["src"])): e(p+"picture file missing")
    f=os.path.join(FACTS,f"llm-{m['id']}.json")
    if not os.path.exists(f): e(p+"no fact list"); return
    for fact,part,phrase in json.load(open(f)):   # every original fact must still be on the page
        src=m["widget"] if part=="next" else m["lesson"][ids.index(part)]
        if not any(phrase in t for t in words(src)) and phrase not in " ".join(words(src)): e(p+f"fact lost: {fact} ({phrase})")
    a=ACTS[str(m["id"])]
    if sorted(a)!=["decide","match","sort"]: e(p+"activities "+str(sorted(a)))
    if any(not i["why"] or not 0<=i["g"]<len(a["sort"]["groups"]) for i in a["sort"]["items"]): e(p+"sort")
    for i in a["decide"]["items"]:
        if not 0<=i["answer"]<len(i["options"]) or any(not o["why"] for o in i["options"]): e(p+"decide")
    qs={q["q"].lower() for q in m["quiz"]}
    for t in [i["q"] for i in a["decide"]["items"]]+[i["t"] for i in a["sort"]["items"]]+[c["turn"]["q"] for c in m["lesson"]]:
        if t.lower() in qs: e(p+"quiz question copied: "+t)
    taught=json.load(open(f.replace(".json","-taught.json")))
    if not m["widget"].get("tries"): e(p+"no tries")
    for w,_ in a["match"]["pairs"]:   # every match word is explained in the part named for it
        c=taught["match"].get(w)
        if c not in ids: e(p+"match word has no part: "+w); continue
        if w.lower() not in " ".join(words(m["lesson"][ids.index(c)])).lower(): e(p+f"match word {w} is not in part {c}")
    def tells(rows,what):   # the right answer must not give itself away by being the longest
        n=sum(len(o[a])>max(len(x) for i,x in enumerate(o) if i!=a) for o,a in rows)
        if n>len(rows)*.5: e(p+f"{what}: right answer is the longest in {n} of {len(rows)}")
    tells([(q["options"],q["answer"]) for q in m["quiz"]],"quiz")
    tells([([o["t"] for o in c["turn"]["options"]],c["turn"]["answer"]) for c in m["lesson"]]+[([o["t"] for o in i["options"]],i["answer"]) for i in a["decide"]["items"]],"turns and decide")
    if max(sum(q["answer"]==k for q in m["quiz"]) for k in range(4))>4: e(p+"quiz answers bunched")
    if len({c["turn"]["answer"] for c in m["lesson"]})<2 or len({i["answer"] for i in a["decide"]["items"]})<2: e(p+"turn or decide answers all in one place")
    seen=[]                      # near-copies: turns, sort and decide against quiz and scenario
    big=lambda t:{w for w in re.findall(r"[a-z]{5,}",t.lower())}-{"model","which","would","about","there","could","their","these","other"}
    test=[q["q"]+" "+q["options"][q["answer"]] for q in m["quiz"]]+story(m)
    for t in [i["q"]+" "+i["options"][i["answer"]]["t"] for i in a["decide"]["items"]]+[i["t"] for i in a["sort"]["items"]]+[c["turn"]["q"]+" "+c["turn"]["options"][c["turn"]["answer"]]["t"] for c in m["lesson"]]:
        for u in test:
            A,B=big(t),big(u); k=len(A&B)/max(1,min(len(A),len(B)))
            if len(A&B)>=4 and k>=.5: e(p+f"near-copy: '{t[:60]}' / '{u[:60]}' {sorted(A&B)}")
    for k,n in(("sort",len(a["sort"]["items"])),("decide",len(a["decide"]["items"])),("quiz",len(m["quiz"]))):
        if len(taught[k])!=n or any(x not in ids for x in taught[k]): e(p+"taught list "+k)
for m in mods:
    i=m["id"]; p=f"M{i}: "
    if i not in M: e(p+"bad id"); continue
    if not 4<=len(m["lesson"])<=6: e(p+"lesson count")
    if new(m): check_new(m,p)
    figs=[s for s in m["lesson"] if s.get("figure")]
    if not new(m) and len(figs)<3: e(p+"fewer than 3 figures")
    for s in figs:
        try:
            r=ET.fromstring(s["figure"])
            if "script" in s["figure"] or "http" in s["figure"].replace("http://www.w3.org/2000/svg",""): e(p+"svg external/script")
            if r.get("viewBox")!="0 0 600 260": e(p+"viewBox")
            for t in r.iter():
                if t.get("font-size") and int(t.get("font-size"))<16: e(p+"small font")
        except Exception as x: e(p+f"svg parse {x}")
    for s in [] if new(m) else m["lesson"]:
        n=s["text"].count(". ")+1
        if n>6: e(p+f"long section {s['heading']} ({n})")
    if len(m["quiz"])!=(10 if new(m) else 4): e(p+"quiz count")
    for q in m["quiz"]:
        if len(q["options"])!=4 or not 0<=q["answer"]<4: e(p+"quiz answer")
    if len({q["answer"] for q in m["quiz"]})<3: e(p+"quiz answers not varied")
    sc=m["scenario"]
    if "happened" in sc["steps"][0]: check_story(sc,p,os.path.join(os.path.dirname(SRC),".."))
    elif len(sc["steps"])!=3: e(p+"scenario steps")
    for st in sc["steps"]:
        if "happened" in st: continue
        if len(st["options"])!=3 or sum(o["best"] for o in st["options"])!=1: e(p+"scenario best")
    w=m["widget"]; dt=w["data"]
    if w["type"]!=M[i]: e(p+f"widget type {w['type']}"); continue
    t=w["type"]
    if t=="tokenizer":
        if len(dt["samples"])!=3: e(p+"samples")
    elif t=="nextword":
        if len(dt["prompts"])!=3: e(p+"prompts")
        for q in dt["prompts"]:
            if len(q["next"])!=5 or abs(sum(x[1] for x in q["next"])-1)>0.011: e(p+"nextword probs")
    elif t=="temperature":
        if len(dt["next"])!=6 or abs(sum(x[1] for x in dt["next"])-1)>0.011: e(p+"temp probs")
    elif t=="attention":
        if dt["tokens"]!=dt["sentence"].split(): e(p+"tokens != sentence")
        if len(dt["focus"])!=2: e(p+"focus count")
        for k,v in dt["focus"].items():
            if k not in dt["tokens"]: e(p+"focus key")
            if sum(v.values())>1.0001: e(p+"attn sum")
            for n in v:
                if n not in dt["tokens"]: e(p+f"attn token {n}")
    elif t=="contextwindow":
        if len(dt["messages"])!=8: e(p+"8 msgs")
        if sum(x["tokens"] for x in dt["messages"])<=dt["limit"]: e(p+"tokens<=limit")
    elif t=="rag":
        if len(dt["docs"])!=5 or len(dt["questions"])!=3: e(p+"rag counts")
        for q in dt["questions"]:
            if not 0<=q["best"]<5: e(p+"rag best")
    elif t=="agentloop":
        if not 7<=len(dt["steps"])<=9: e(p+"agent steps")
        if any(s["type"] not in("think","tool","result","answer") for s in dt["steps"]): e(p+"step type")
    elif t=="evals":
        if len(dt["cases"])!=6: e(p+"cases")
        if not any(c["good"] for c in dt["cases"]) or all(c["good"] for c in dt["cases"]): e(p+"mix")
print("FAILED" if errs else "PASS")
for x in errs: print(" -",x)
sys.exit(1 if errs else 0)
