# Permit modules that have the new lessons: same checks as the AI course. Old modules must still match git (nothing lost by accident).
import json,os,subprocess,sys
from checks import errs,e,new,check_new,check_story,ROOT
d=json.load(open(os.path.join(ROOT,"src","permit.content.json"))); n=0
was=json.loads(subprocess.check_output(["git","-C",ROOT,"show","99a9053:src/permit.content.json"]))   # before the new lessons
old={m["id"]:m for m in was["modules"]}
for k in was:
    if k not in ("modules","pool") and was[k]!=d.get(k): e("changed by accident: "+k)
# practice test: only the choices may change. Same questions, same handbook sections, and the old explanation is still there word for word.
if len(d["pool"])!=len(was["pool"]): e("practice test: number of questions changed")
for i,(a,b) in enumerate(zip(was["pool"],d["pool"])):
    if (a["q"],a.get("ref"))!=(b["q"],b.get("ref")) or not b["why"].startswith(a["why"].rstrip()): e(f"practice test {i}: question, section or explanation changed")
    if len(set(b["options"]))!=4 or not 0<=b["answer"]<4: e(f"practice test {i}: choices")
if len(d["modules"])!=10: e("need 10 modules")
for m in d["modules"]:
    if not isinstance(m["lesson"][0],dict) or "idea" not in m["lesson"][0]:
        if m!=old[m["id"]]: e(f"M{m['id']}: old module changed by accident")
        continue
    n+=1; p=f"M{m['id']}: "; check_new(m,p,"permit"); check_story(m["scenario"],p,ROOT)
    if len(m["quiz"])!=10: e(p+"quiz count")
    for q in m["quiz"]:
        if len(q["options"])!=4 or not 0<=q["answer"]<4 or not q.get("why",q.get("explain")): e(p+"quiz answer or note")
print("PASS" if not errs else "\n".join(errs)); print("new permit modules checked:",n); sys.exit(bool(errs))
