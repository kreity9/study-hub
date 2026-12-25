"""Build Davon's Study Hub into one index.html.

Usage:  python3 build.py              # add video fields for every video file that exists
        python3 build.py --no-video   # no video fields (lessons say "video still being made")
All paths are relative to this file's folder.
"""
import json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, "src")
NO_VIDEO = "--no-video" in sys.argv
GH_LIVE = "--github" in sys.argv   # turn on once the python-class repo exists on GitHub


def read(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        return f.read()


def load(name):
    return json.loads(read(name))


def esc(x):
    return json.dumps(x, ensure_ascii=False).replace("</", "<\\/")


def sub_once(text, mapping):
    """Replace every marker in one pass, so injected text is never re-scanned."""
    pat = re.compile("|".join(re.escape(k) for k in mapping))
    found = set(pat.findall(text))
    missing = set(mapping) - found
    if missing:
        raise SystemExit("markers not found: %s" % sorted(missing))
    return pat.sub(lambda m: mapping[m.group(0)], text)


def add_videos(course, folder):
    n = 0
    for m in course["modules"]:
        m.pop("video", None)
        vp = "videos/%s/m%s.mp4" % (folder, m["id"])
        if not NO_VIDEO and os.path.exists(os.path.join(D, vp)):
            m["video"] = vp
            n += 1
    return n


py, llm, permit = load("py.content.json"), load("llm.content.json"), load("permit.content.json")
py_act, llm_act, permit_act = load("py.activities.json"), load("llm.activities.json"), load("permit.activities.json")
az, az_act = load("azure.content.json"), load("azure.activities.json")
nv_py, nv_llm, nv_az, nv_pm = add_videos(py, "py"), add_videos(llm, "llm"), add_videos(az, "azure"), add_videos(permit, "permit")

pyengine_js = sub_once(read("pyengine.js"), {"__PY_HARNESS__": esc(read("pyharness.py"))})
py_js = sub_once(read("py.js"), {"__PY_CONTENT__": esc(py), "__PY_ACT__": esc(py_act), "__GH_LIVE__": "true" if GH_LIVE else "false"})
llm_js = sub_once(read("llm.js"), {"__LLM_CONTENT__": esc(llm), "__LLM_ACT__": esc(llm_act)})
permit_js = sub_once(read("permit.js"), {"__PERMIT_CONTENT__": esc(permit), "__PERMIT_ACT__": esc(permit_act)})
azure_js = sub_once(read("azure.js"), {"__AZ_CONTENT__": esc(az), "__AZ_ACT__": esc(az_act)})

out = sub_once(read("shell.html"), {
    "/*STORE_JS*/": read("sbsync.js").replace("/*SB_PUBLIC_KEY*/", open(os.path.join(D, "sb_public_key.txt")).read().strip() if os.path.exists(os.path.join(D, "sb_public_key.txt")) else "/*SB_PUBLIC_KEY*/") + "\n" + read("store.js"),
    "/*HUB_CSS*/": read("hub.css"),
    "/*UI_JS*/": read("ui.js"),
    "/*LESSON_JS*/": read("lesson.js"),
    "/*ACTIVITIES_JS*/": read("activities.js"),
    "/*SIGNS_JS*/": read("signs.js"),
    "/*SCENARIO_JS*/": read("scenario.js"),
    "/*STREET_JS*/": read("street.js"),
    "/*PYENGINE_JS*/": pyengine_js,
    "/*PY_JS*/": py_js,
    "/*LLM_JS*/": llm_js,
    "/*PERMIT_JS*/": permit_js,
    "/*AZW_JS*/": read("azure.widgets.js"),
    "/*AZURE_JS*/": azure_js,
})
with open(os.path.join(D, "index.html"), "w", encoding="utf-8") as f:
    f.write(out)
print("built index.html: python %d modules (%d videos), llm %d modules (%d videos), permit %d modules (%d videos) + %d pool, azure %d modules (%d videos); %d KB"
      % (len(py["modules"]), nv_py, len(llm["modules"]), nv_llm, len(permit["modules"]), nv_pm, len(permit["pool"]), len(az["modules"]), nv_az, len(out) // 1024))
