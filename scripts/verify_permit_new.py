# Permit modules that have the new lessons: same checks as the AI course. Old modules must still match git (nothing lost by accident).
import json,os,sys
from checks import errs,e,new,check_new,check_story,ROOT
d=json.load(open(os.path.join(ROOT,"src","permit.content.json"))); n=0
if len(d["modules"])!=10: e("need 10 modules")
for m in d["modules"]:
    if not isinstance(m["lesson"][0],dict) or "idea" not in m["lesson"][0]: continue
    n+=1; p=f"M{m['id']}: "; check_new(m,p,"permit"); check_story(m["scenario"],p,ROOT)
    if len(m["quiz"])!=10: e(p+"quiz count")
    for q in m["quiz"]:
        if len(q["options"])!=4 or not 0<=q["answer"]<4 or not q.get("why",q.get("explain")): e(p+"quiz answer or note")
print("PASS" if not errs else "\n".join(errs)); print("new permit modules checked:",n); sys.exit(bool(errs))
