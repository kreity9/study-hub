# Checks shared by every course that has the new lessons (used by verify_llm.py and verify_permit_new.py)
import json,os,re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
errs=[]
def e(m): errs.append(m)
def new(m): return "idea" in m["lesson"][0]
def words(x):   # every piece of text inside a part
    if isinstance(x,str): return [x]
    return [t for v in (x.values() if isinstance(x,dict) else x if isinstance(x,list) else []) for t in words(v)]
def story(m):   # one line of text per decision, for the near-copy check. Old stories have "situation", new ones have five full decisions
    return [x["happened"]+" "+x["options"][x["answer"]]["t"] if "happened" in x else x["situation"]+" "+next(o["text"] for o in x["options"] if o["best"]) for x in m["scenario"]["steps"]]
def check_story(sc,p,root):   # a new story: five decisions, each with what happened, what you see, what is needed, three choices that each explain themselves
    if len(sc["steps"])!=5: e(p+"scenario needs 5 decisions")
    if len(sc.get("needs",""))>30 or not sc.get("needs","").startswith("What "): e(p+"the needs label must be short, like What Rosa needs")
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
def check_new(m,p,K):   # K is the course: llm, permit, azure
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
    if not os.path.exists(os.path.join(ROOT,m["picture"]["src"])): e(p+"picture file missing")
    f=os.path.join(HERE,"facts",f"{K}-{m['id']}.json")
    if not os.path.exists(f): e(p+"no fact list"); return
    for fact,part,phrase in json.load(open(f)):   # every original fact must still be on the page
        src=m["widget"] if part=="next" else m["lesson"][ids.index(part)]
        if not any(phrase in t for t in words(src)) and phrase not in " ".join(words(src)): e(p+f"fact lost: {fact} ({phrase})")
    a=json.load(open(os.path.join(ROOT,"src",K+".activities.json")))[str(m["id"])]
    if sorted(a)!=["decide","match","sort"]: e(p+"activities "+str(sorted(a)))
    if any(not i["why"] or not 0<=i["g"]<len(a["sort"]["groups"]) for i in a["sort"]["items"]): e(p+"sort")
    for i in a["decide"]["items"]:
        if not 0<=i["answer"]<len(i["options"]) or any(not o["why"] for o in i["options"]): e(p+"decide")
    qs={q["q"].lower() for q in m["quiz"]}
    for t in [i["q"] for i in a["decide"]["items"]]+[i["t"] for i in a["sort"]["items"]]+[c["turn"]["q"] for c in m["lesson"]]:
        if t.lower() in qs: e(p+"quiz question copied: "+t)
    taught=json.load(open(f.replace(".json","-taught.json")))
    if m.get("widget") and not m["widget"].get("tries"): e(p+"no tries")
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
    big=lambda t:{w for w in re.findall(r"[a-z]{5,}",t.lower())}-{"model","which","would","about","there","could","their","these","other"}-({"azure","storage","virtual","network","resource","region","internet","group","service","server","traffic","datacenter"} if K=="azure" else set())
    test=[q["q"]+" "+q["options"][q["answer"]] for q in m["quiz"]]+story(m)
    for t in [i["q"]+" "+i["options"][i["answer"]]["t"] for i in a["decide"]["items"]]+[i["t"] for i in a["sort"]["items"]]+[c["turn"]["q"]+" "+c["turn"]["options"][c["turn"]["answer"]]["t"] for c in m["lesson"]]:
        for u in test:
            A,B=big(t),big(u); k=len(A&B)/max(1,min(len(A),len(B)))
            if len(A&B)>=4 and k>=.5: e(p+f"near-copy: '{t[:60]}' / '{u[:60]}' {sorted(A&B)}")
    if "scenario" in taught and (len(taught["scenario"])!=len(m["scenario"]["steps"]) or any(x not in ids for y in taught["scenario"] for x in y)): e(p+"taught list scenario")
    for q in m["quiz"]:   # the quiz must not replay a moment from the story
        for u in story(m):
            A,B=big(q["q"]+" "+q["options"][q["answer"]]),big(u); k=len(A&B)/max(1,min(len(A),len(B)))
            if len(A&B)>=4 and k>=.5: e(p+f"quiz repeats the story: '{q['q'][:60]}' / '{u[:60]}' {sorted(A&B)}")
    for k,n in(("sort",len(a["sort"]["items"])),("decide",len(a["decide"]["items"])),("quiz",len(m["quiz"]))):
        if len(taught[k])!=n or any(x not in ids for x in taught[k]): e(p+"taught list "+k)
