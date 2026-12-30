#!/usr/bin/env python3
"""Run skill eval cases and produce a reviewable transcript.

For every case in evals/<skill>/cases.yaml the harness builds two prompts:
one with the skill loaded (SKILL.md plus every file under references/) and one
without it. It then either asks a model for both answers, or writes the prompts
so a person or a reviewing agent can answer them.

Model modes:
  --model-cmd "CMD"   runs CMD once per prompt, sends the prompt on stdin, and
                      records stdout as the answer.
  --api openai        calls an OpenAI-compatible chat endpoint. Needs
                      EVAL_API_BASE (default https://api.openai.com/v1),
                      EVAL_API_KEY and EVAL_MODEL.
  --api anthropic     calls the Anthropic messages endpoint. Needs
                      EVAL_API_KEY and EVAL_MODEL.
  (none)              transcript mode: writes prompts and a blank review sheet.

Usage:
  python3 scripts/run_evals.py [repo] [--skill NAME ...] [--out eval-runs/latest] [--model-cmd CMD | --api openai|anthropic]

Exit codes: 0 finished, 2 usage or case-file error, 3 model call failed.
"""
from skill_catalog import compatibility_names
import datetime, json, os, subprocess, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def parse_cases(text):
    """Parse the small YAML subset used by evals/<skill>/cases.yaml."""
    data = {"cases": {}}
    cur_case = None
    cur_list = None
    for raw in text.split("\n"):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        if indent == 0 and line != "cases:":
            k, _, v = line.partition(":")
            data[k.strip()] = unquote(v.strip())
            cur_case = cur_list = None
        elif indent == 0 and line == "cases:":
            cur_case = cur_list = None
        elif indent == 2 and line.endswith(":"):
            cur_case = line[:-1].strip()
            data["cases"][cur_case] = {}
            cur_list = None
        elif indent == 4:
            k, _, v = line.partition(":")
            k = k.strip(); v = v.strip()
            if v == "":
                data["cases"][cur_case][k] = []
                cur_list = k
            else:
                data["cases"][cur_case][k] = unquote(v)
                cur_list = None
        elif indent >= 6 and line.startswith("- ") and cur_case and cur_list:
            data["cases"][cur_case][cur_list].append(unquote(line[2:].strip()))
        else:
            raise ValueError(f"unexpected line: {raw}")
    return data

def unquote(v):
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v

def skill_text(repo, skill):
    base = os.path.join(repo, "skills", skill)
    parts = [open(os.path.join(base, "SKILL.md"), encoding="utf8").read()]
    ref = os.path.join(base, "references")
    if os.path.isdir(ref):
        for dp, dn, fn in os.walk(ref):
            for f in sorted(fn):
                if f.endswith(".md"):
                    p = os.path.join(dp, f)
                    relp = os.path.relpath(p, base)
                    parts.append(f"\n\n===== {relp} =====\n\n" + open(p, encoding="utf8").read())
    return "".join(parts)

SYSTEM = "You are a careful marketing assistant. Answer the user's request. If a skill is provided, follow it exactly, including any required reading it names."

def build_prompt(skill, text, prompt, with_skill):
    if with_skill:
        return f"{SYSTEM}\n\n<skill name=\"{skill}\">\n{text}\n</skill>\n\nUser request:\n{prompt}\n"
    return f"{SYSTEM}\n\nUser request:\n{prompt}\n"

def call_cmd(cmd, prompt):
    r = subprocess.run(cmd, shell=True, input=prompt, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError(f"model command failed ({r.returncode}): {r.stderr[:500]}")
    return r.stdout

def post(url, headers, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read().decode())

def call_api(kind, prompt):
    key = os.environ.get("EVAL_API_KEY")
    model = os.environ.get("EVAL_MODEL")
    if not key or not model:
        raise RuntimeError("EVAL_API_KEY and EVAL_MODEL must be set")
    if kind == "openai":
        base = os.environ.get("EVAL_API_BASE", "https://api.openai.com/v1").rstrip("/")
        out = post(base + "/chat/completions", {"Authorization": "Bearer " + key, "Content-Type": "application/json"},
                   {"model": model, "messages": [{"role": "user", "content": prompt}]})
        return out["choices"][0]["message"]["content"]
    if kind == "anthropic":
        base = os.environ.get("EVAL_API_BASE", "https://api.anthropic.com").rstrip("/")
        out = post(base + "/v1/messages", {"x-api-key": key, "anthropic-version": "2023-06-01", "Content-Type": "application/json"},
                   {"model": model, "max_tokens": 8000, "messages": [{"role": "user", "content": prompt}]})
        return "".join(b.get("text", "") for b in out["content"])
    raise RuntimeError("unknown api " + kind)

def main(argv):
    repo = "."
    skills, out, cmd, api = [], None, None, None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--skill":
            skills.append(argv[i + 1]); i += 2
        elif a == "--out":
            out = argv[i + 1]; i += 2
        elif a == "--model-cmd":
            cmd = argv[i + 1]; i += 2
        elif a == "--api":
            api = argv[i + 1]; i += 2
        elif a.startswith("-"):
            print(__doc__); return 2
        else:
            repo = a; i += 1
    if cmd and api:
        print("choose --model-cmd or --api, not both"); return 2
    eroot = os.path.join(repo, "evals")
    if not os.path.isdir(eroot):
        print("no evals/ folder"); return 2
    mode = "model-cmd" if cmd else (f"api:{api}" if api else "transcript")
    out = out or os.path.join(repo, "eval-runs", datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    os.makedirs(out, exist_ok=True)
    records = []
    mirrors = compatibility_names(repo)
    skills = [mirrors.get(name, name) for name in skills]
    for d in sorted(os.listdir(eroot)):
        if d in mirrors:
            continue
        p = os.path.join(eroot, d, "cases.yaml")
        if not os.path.isfile(p) or (skills and d not in skills):
            continue
        if not os.path.isfile(os.path.join(repo, "skills", d, "SKILL.md")):
            print(f"eval folder {d} does not name an existing skill"); return 2
        try:
            data = parse_cases(open(p, encoding="utf8").read())
        except Exception as e:
            print(f"{p}: {e}"); return 2
        text = skill_text(repo, d)
        for cid, c in data["cases"].items():
            rec = {"skill": d, "case": cid, "prompt": c.get("prompt", ""), "pass": c.get("pass", []),
                   "fail": c.get("fail", []), "with_vs_without_skill": c.get("with_vs_without_skill", "")}
            for label, ws in (("with_skill", True), ("without_skill", False)):
                pr = build_prompt(d, text, rec["prompt"], ws)
                fn = f"{d}__{cid}__{label}"
                open(os.path.join(out, fn + ".prompt.txt"), "w", encoding="utf8").write(pr)
                if mode != "transcript":
                    try:
                        ans = call_cmd(cmd, pr) if cmd else call_api(api, pr)
                    except Exception as e:
                        print(f"model call failed for {fn}: {e}"); return 3
                    rec[label] = ans
                    open(os.path.join(out, fn + ".answer.md"), "w", encoding="utf8").write(ans)
            records.append(rec)
    lines = ["# Eval transcript", "", f"Mode: {mode}", f"Cases: {len(records)}", "",
             "Review each case: every pass item must be true and no fail item may be true. Compare the answer with the skill against the answer without it.", ""]
    for r in records:
        lines += [f"## {r['skill']} / {r['case']}", "", "Request:", "", "> " + r["prompt"].replace("\n", "\n> "), "", "Pass if:", ""]
        lines += [f"- [ ] {x}" for x in r["pass"]]
        lines += ["", "Fail if:", ""] + [f"- [ ] {x}" for x in r["fail"]]
        lines += ["", "Expected difference with the skill: " + r["with_vs_without_skill"], ""]
        for label in ("with_skill", "without_skill"):
            lines.append(f"Prompt ({label.replace('_', ' ')}): {r['skill']}__{r['case']}__{label}.prompt.txt")
            if label in r:
                lines += ["", f"Answer ({label.replace('_', ' ')}):", "", r[label].strip(), ""]
        lines += ["", "Verdict: [ ] pass  [ ] fail    Reviewer:", "", "Evidence:", ""]
    open(os.path.join(out, "transcript.md"), "w", encoding="utf8").write("\n".join(lines) + "\n")
    json.dump({"mode": mode, "cases": records}, open(os.path.join(out, "results.json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)
    print(f"mode={mode} cases={len(records)} out={out}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
