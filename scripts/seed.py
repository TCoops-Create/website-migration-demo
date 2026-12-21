#!/usr/bin/env python3
"""Seeds the Website Migration demo: labels, milestones, project, fields, issues, links.
Resumable: progress is kept in scripts/state.json. Usage: python3 scripts/seed.py <step>
Steps: repo | project | issues | items | links"""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import backlog as B

GH = os.environ.get("GH", "gh")
STATE_FILE = os.environ.get("STATE") or os.path.join(os.path.dirname(__file__), "state.json")
T0 = time.time()
BUDGET = float(os.environ.get("BUDGET", "150"))
state = json.load(open(STATE_FILE)) if os.path.exists(STATE_FILE) else {}
def save(): json.dump(state, open(STATE_FILE, "w"), indent=1)
def out_of_time(): return time.time() - T0 > BUDGET

def rest(method, path, body=None, ok_fail=False):
    cmd = [GH, "api", "-X", method, path]
    if body is not None: cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=json.dumps(body) if body is not None else None, capture_output=True, text=True)
    if r.returncode != 0:
        if ok_fail: return {"_error": r.stdout + r.stderr}
        raise SystemExit(f"REST {method} {path} failed: {r.stdout} {r.stderr}")
    return json.loads(r.stdout) if r.stdout.strip() else {}

def gql(query, variables=None):
    r = subprocess.run([GH, "api", "graphql", "--input", "-"], input=json.dumps({"query": query, "variables": variables or {}}), capture_output=True, text=True)
    d = json.loads(r.stdout) if r.stdout.strip() else {}
    if r.returncode != 0 or d.get("errors"):
        raise SystemExit(f"GraphQL failed: {r.stdout[:1500]} {r.stderr[:500]}")
    return d["data"]

R = f"repos/{getattr(B, 'REPO_OWNER', B.ORG)}/{B.REPO}"
TYPE_LABEL = {"Epic": "epic", "Story": "story", "Task": "task", "Spike": "spike", "Bug": "bug", "Risk": "risk"}
NATIVE_TYPE = {"Epic": "Feature", "Story": "Task", "Task": "Task", "Spike": "Task", "Bug": "Bug", "Risk": "Task"}
EPIC = {e[0]: e for e in B.EPICS}

def step_repo():
    existing = {l["name"] for l in rest("GET", f"{R}/labels?per_page=100")}
    for name, color, desc in B.LABELS:
        if name in existing: rest("PATCH", f"{R}/labels/{name}", {"color": color, "description": desc})
        else: rest("POST", f"{R}/labels", {"name": name, "color": color, "description": desc})
    for old in ["documentation", "duplicate", "enhancement", "good first issue", "help wanted", "invalid", "question", "wontfix"]:
        if old in existing: rest("DELETE", f"{R}/labels/{old.replace(' ', '%20')}")
    ms = {m["title"]: m["number"] for m in rest("GET", f"{R}/milestones?state=all&per_page=100")}
    for title, due, desc in B.MILESTONES:
        if title not in ms:
            ms[title] = rest("POST", f"{R}/milestones", {"title": title, "due_on": due + "T23:59:59Z", "description": desc})["number"]
    state["milestones"] = ms; save(); print("labels + milestones ok", ms)

OPT = lambda n, c, d="": {"name": n, "color": c, "description": d}
FIELDS = {
 "Priority": [OPT("P0", "RED", "Critical: launch blocker"), OPT("P1", "ORANGE", "High"), OPT("P2", "YELLOW", "Medium"), OPT("P3", "GRAY", "Low")],
 "Work type": [OPT("Epic", "PURPLE"), OPT("Story", "GREEN"), OPT("Task", "BLUE"), OPT("Spike", "YELLOW"), OPT("Bug", "RED"), OPT("Risk", "ORANGE")],
 "Workstream": [OPT(n, c) for n, c in [("Discovery & Planning", "GRAY"), ("Content & IA", "PINK"), ("UX & Design", "PURPLE"), ("Platform & Build", "BLUE"), ("Integrations", "GREEN"), ("SEO & Redirects", "YELLOW"), ("QA & Accessibility", "ORANGE"), ("Cutover & Hypercare", "RED"), ("Governance & Training", "GRAY")]],
 "Phase": [OPT(n, c) for n, c in [("1 Discover", "GRAY"), ("2 Define", "PURPLE"), ("3 Build", "BLUE"), ("4 Migrate", "YELLOW"), ("5 Launch", "GREEN"), ("6 Hypercare", "ORANGE")]],
 "Team": [OPT(n, c) for n, c in [("PM", "GRAY"), ("BA", "BLUE"), ("UX", "PURPLE"), ("Dev", "GREEN"), ("Content", "PINK"), ("SEO", "YELLOW"), ("QA", "ORANGE"), ("Analytics", "RED")]],
 "Risk level": [OPT("High", "RED"), OPT("Medium", "ORANGE"), OPT("Low", "GREEN")],
}
STATUS = [OPT("Backlog", "GRAY", "Not yet ready for a sprint"), OPT("Ready", "BLUE", "Refined and ready to start"), OPT("In progress", "YELLOW", "Being worked on"),
          OPT("In review", "PURPLE", "Awaiting review or sign-off"), OPT("Blocked", "RED", "Waiting on a dependency"), OPT("Done", "GREEN", "Complete")]

def load_fields():
    d = gql("""query($id:ID!){node(id:$id){...on ProjectV2{fields(first:50){nodes{
      ...on ProjectV2Field{id name} ...on ProjectV2SingleSelectField{id name options{id name}}
      ...on ProjectV2IterationField{id name configuration{iterations{id title} completedIterations{id title}}}}}}}}""", {"id": state["project_id"]})
    f = {}
    for n in d["node"]["fields"]["nodes"]:
        e = {"id": n["id"]}
        if "options" in n: e["options"] = {o["name"]: o["id"] for o in n["options"]}
        if "configuration" in n: e["iterations"] = {i["title"]: i["id"] for i in n["configuration"]["iterations"] + n["configuration"]["completedIterations"]}
        f[n["name"]] = e
    state["fields"] = f; save(); return f

def step_project():
    if "project_id" not in state:
        ids = gql("query($o:String!,$r:String!){organization(login:$o){id} repository(owner:$o,name:$r){id}}", {"o": B.ORG, "r": B.REPO})
        p = gql("mutation($o:ID!,$t:String!,$r:ID!){createProjectV2(input:{ownerId:$o,title:$t,repositoryId:$r}){projectV2{id number url}}}",
                {"o": ids["organization"]["id"], "t": B.PROJECT_TITLE, "r": ids["repository"]["id"]})["createProjectV2"]["projectV2"]
        state.update(project_id=p["id"], project_number=p["number"], project_url=p["url"]); save()
        gql("mutation($p:ID!,$d:String!,$m:String!){updateProjectV2(input:{projectId:$p,shortDescription:$d,readme:$m,public:false}){projectV2{id}}}",
            {"p": p["id"], "d": "Demo: backlog, sprints, roadmap and reporting for a website migration.", "m": open(os.path.join(os.path.dirname(__file__), "..", "docs", "project-readme.md")).read()})
    f = load_fields()
    if "Backlog" not in f["Status"].get("options", {}):
        gql("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:$o}){projectV2Field{...on ProjectV2SingleSelectField{id}}}}", {"f": f["Status"]["id"], "o": STATUS})
    for name, opts in FIELDS.items():
        if name not in f:
            gql("mutation($p:ID!,$n:String!,$o:[ProjectV2SingleSelectFieldOptionInput!]){createProjectV2Field(input:{projectId:$p,dataType:SINGLE_SELECT,name:$n,singleSelectOptions:$o}){projectV2Field{...on ProjectV2SingleSelectField{id}}}}", {"p": state["project_id"], "n": name, "o": opts})
    for name, dt in [("Estimate", "NUMBER"), ("Start date", "DATE"), ("Target date", "DATE")]:
        if name not in f:
            gql("mutation($p:ID!,$n:String!,$d:ProjectV2CustomFieldType!){createProjectV2Field(input:{projectId:$p,dataType:$d,name:$n}){projectV2Field{...on ProjectV2Field{id}}}}", {"p": state["project_id"], "n": name, "d": dt})
    if "Sprint" not in f:
        its = [{"title": t, "startDate": s, "duration": 14} for t, s in B.SPRINTS]
        gql("mutation($p:ID!,$c:ProjectV2IterationFieldConfigurationInput!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:\"Sprint\",iterationConfiguration:$c}){projectV2Field{...on ProjectV2IterationField{id}}}}",
            {"p": state["project_id"], "c": {"startDate": B.SPRINTS[0][1], "duration": 14, "iterations": its}})
    f = load_fields()
    print(state["project_url"]); print({k: list(v.get("options", v.get("iterations", {})).keys()) for k, v in f.items()})

def all_items():
    rows = [dict(key=e[0], type="Epic", title=e[1], epic=None, ws=e[2], phase=e[3], pri=e[4], est=None, sprint=None, status=e[5], team="PM", start=e[6], target=e[7], ms=e[8], summary=e[9]) for e in B.EPICS]
    for t, title, ek, pri, est, sp, st, team, summ in B.ITEMS:
        e = EPIC[ek]
        rows.append(dict(key=title, type=t, title=title, epic=ek, ws=e[2], phase=e[3], pri=pri, est=est, sprint=sp, status=st, team=team,
                         start=B.SPRINTS[sp - 1][1] if sp else B.UNSCHEDULED_DATES.get(title, (None, None))[0],
                         target=B.SPRINT_END[sp] if sp else B.UNSCHEDULED_DATES.get(title, (None, None))[1], ms=e[8], summary=summ))
    return rows

def body(r):
    if r["type"] == "Epic":
        return f"## Outcome\n{r['summary']}\n\n## Scope\nStories are tracked as sub-issues of this epic.\n\n## Definition of done\n- [ ] All sub-issues closed\n- [ ] Milestone exit criteria met\n- [ ] Demo given at sprint review\n\n_Workstream: {r['ws']} · Phase: {r['phase']}_"
    if r["type"] == "Bug":
        return f"## What is happening\n{r['summary']}\n\n## Expected\nBehaviour matches the approved design and acceptance criteria.\n\n## Steps to reproduce\n1. Open the test environment\n2. Follow the affected journey\n3. Observe the defect\n\n## Severity\n{r['pri']}\n\n_Sample data for demo purposes._"
    if r["type"] == "Risk":
        return f"## Risk\n{r['summary']}\n\n## Impact\nSchedule and quality of the launch.\n\n## Likelihood / level\n{B.RISK_LEVEL.get(r['title'], 'Medium')}\n\n## Mitigation\n- [ ] Owner assigned\n- [ ] Mitigation agreed with steering group\n- [ ] Reviewed at each sprint review\n\n_Sample data for demo purposes._"
    ac = "\n".join(f"- [ ] {a}" for a in B.AC[r["ws"]])
    head = "## Goal" if r["type"] != "Spike" else "## Question to answer (time-boxed)"
    return f"{head}\n{r['summary']}\n\n## Acceptance criteria\n{ac}\n\n## Notes\nEstimate: {r['est']} points · Team: {r['team']}\n\n_Sample data for demo purposes._"

def step_issues():
    iss = state.setdefault("issues", {})
    me = state.get("me") or rest("GET", "user")["login"]; state["me"] = me
    ms = state["milestones"]
    for r in all_items():
        if out_of_time(): break
        if r["key"] in iss: continue
        labels = [TYPE_LABEL[r["type"]]]
        if r["status"] == "Blocked": labels.append("blocked")
        if r["ws"] == "SEO & Redirects": labels.append("seo")
        if "ccessib" in r["title"]: labels.append("accessibility")
        if r["team"] == "Content": labels.append("content")
        if r["status"] == "Backlog" and r["sprint"] is None and r["type"] not in ("Epic",): labels.append("needs-refinement")
        payload = {"title": r["title"], "body": body(r), "labels": labels, "milestone": ms[B.MILESTONES[r["ms"]][0]], "type": NATIVE_TYPE[r["type"]]}
        if r["team"] == "PM" or r["title"] in ("Build base theme and global header and footer", "Header navigation overlaps logo below 768px"): payload["assignees"] = [me]
        i = rest("POST", f"{R}/issues", payload)
        iss[r["key"]] = {"number": i["number"], "id": i["id"], "node_id": i["node_id"]}; save()
        if r["status"] == "Done":
            rest("PATCH", f"{R}/issues/{i['number']}", {"state": "closed", "state_reason": "completed"})
        time.sleep(1.0)
    print(f"issues created: {len(iss)}/{len(all_items())}")

def step_items():
    f = state["fields"]; items = state.setdefault("items", {}); iss = state["issues"]; P = state["project_id"]
    for r in all_items():
        if out_of_time(): break
        k = r["key"]
        if items.get(k, {}).get("fields_set"): continue
        if k not in items:
            it = gql("mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}", {"p": P, "c": iss[k]["node_id"]})
            items[k] = {"id": it["addProjectV2ItemById"]["item"]["id"]}; save()
        vals = [("Status", "opt", r["status"]), ("Priority", "opt", r["pri"]), ("Work type", "opt", r["type"]), ("Workstream", "opt", r["ws"]), ("Phase", "opt", r["phase"]), ("Team", "opt", r["team"])]
        if r["est"] is not None: vals.append(("Estimate", "num", r["est"]))
        if r["start"]: vals += [("Start date", "date", r["start"]), ("Target date", "date", r["target"])]
        if r["sprint"]: vals.append(("Sprint", "iter", f"Sprint {r['sprint']}"))
        if r["type"] == "Risk": vals.append(("Risk level", "opt", B.RISK_LEVEL[r["title"]]))
        parts = []
        for n, (fname, kind, v) in enumerate(vals):
            fd = f[fname]
            val = {"opt": lambda: f'singleSelectOptionId:"{fd["options"][v]}"', "num": lambda: f"number:{v}", "date": lambda: f'date:"{v}"', "iter": lambda: f'iterationId:"{fd["iterations"][v]}"'}[kind]()
            parts.append(f'm{n}:updateProjectV2ItemFieldValue(input:{{projectId:"{P}",itemId:"{items[k]["id"]}",fieldId:"{fd["id"]}",value:{{{val}}}}}){{projectV2Item{{id}}}}')
        gql("mutation{" + " ".join(parts) + "}")
        items[k]["fields_set"] = True; save()
    print(f"items done: {sum(1 for v in items.values() if v.get('fields_set'))}/{len(all_items())}")

def step_links():
    iss = state["issues"]; done = state.setdefault("links", [])
    for r in all_items():
        if out_of_time(): break
        if not r["epic"] or r["key"] in done: continue
        x = rest("POST", f"{R}/issues/{iss[r['epic']]['number']}/sub_issues", {"sub_issue_id": iss[r["key"]]["id"]}, ok_fail=True)
        if "_error" in x and "already" not in x["_error"].lower(): print("sub-issue fail", r["key"], x["_error"][:200]); continue
        done.append(r["key"]); save(); time.sleep(0.3)
    deps = state.setdefault("deps", [])
    for blocked, blocker in B.DEPENDENCIES:
        tag = blocked + "<-" + blocker
        if tag in deps: continue
        x = rest("POST", f"{R}/issues/{iss[blocked]['number']}/dependencies/blocked_by", {"issue_id": iss[blocker]["id"]}, ok_fail=True)
        if "_error" in x: print("dep fail", tag, x["_error"][:200]); continue
        deps.append(tag); save()
    print(f"sub-issue links: {len(done)}, dependencies: {len(deps)}")


# ---- Backdated rebuild: the issue import API accepts created_at / closed_at, which Insights uses for history ----
from datetime import date, timedelta
def _wk(d):
    while d.weekday() >= 5: d -= timedelta(days=1)
    return d
RISK_CREATED = ["2026-11-24", "2026-12-08", "2026-11-05", "2026-12-02", "2026-11-10"]
def timeline(r, idx):
    """Returns (created, closed-or-None) as dates for a sample item."""
    cap = date(2026, 12, 18); closed = None
    if r["type"] == "Epic":
        created = date(2026, 11, 2) + timedelta(days=idx % 3)
        closed = {"E1": date(2026, 12, 4), "E2": date(2026, 12, 18)}.get(r["key"])
    elif r["type"] == "Risk":
        created = date.fromisoformat(RISK_CREATED[idx % 5]); closed = date(2026, 12, 4) if r["status"] == "Done" else None
    else:
        sp = r["sprint"]
        if r["type"] == "Bug":
            created = date.fromisoformat(B.SPRINTS[sp - 1][1]) + timedelta(days=2 + idx % 3) if sp else cap
        else:
            q = sp or 10
            base = date(2026, 11, 3) if q <= 2 else date(2026, 11, 16) if q <= 4 else date(2026, 12, 1) if q <= 6 else date(2026, 12, 8)
            created = base + timedelta(days=(idx * 2) % 9)
        created = min(_wk(created), cap)
        if r["status"] == "Done":
            start = date.fromisoformat(B.SPRINTS[sp - 1][1])
            closed = date(2026, 12, 21) if sp == 4 else _wk(start + timedelta(days=3 + (idx * 3) % 10))
            if closed <= created: closed = _wk(created + timedelta(days=3))
    return created, closed

def step_import():
    iss = state.setdefault("issues", {}); me = state["me"]; ms = state["milestones"]; H = "Accept: application/vnd.github.golden-comet-preview+json"
    rid = rest("GET", R)["id"]
    def imp(method, path, body=None):
        cmd = [GH, "api", "-X", method, path, "-H", H] + (["--input", "-"] if body is not None else [])
        r = subprocess.run(cmd, input=json.dumps(body) if body is not None else None, capture_output=True, text=True)
        if r.returncode != 0: raise SystemExit(f"import {path}: {r.stdout} {r.stderr}")
        return json.loads(r.stdout)
    for idx, r in enumerate(all_items()):
        if out_of_time(): break
        if r["key"] in iss: continue
        created, closed = timeline(r, idx)
        labels = [TYPE_LABEL[r["type"]]]
        if r["status"] == "Blocked": labels.append("blocked")
        if r["ws"] == "SEO & Redirects": labels.append("seo")
        if "ccessib" in r["title"]: labels.append("accessibility")
        if r["team"] == "Content": labels.append("content")
        if r["status"] == "Backlog" and r["sprint"] is None and r["type"] != "Epic": labels.append("needs-refinement")
        c = f"{created}T{15 + idx % 5}:{idx % 60:02d}:00Z"
        issue = {"title": r["title"], "body": body(r), "created_at": c, "updated_at": c, "closed": bool(closed), "labels": labels, "milestone": ms[B.MILESTONES[r["ms"]][0]]}
        if closed: issue["closed_at"] = issue["updated_at"] = f"{closed}T{20 + idx % 3}:{(idx * 7) % 60:02d}:00Z"
        if r["team"] == "PM" or r["title"] in ("Build base theme and global header and footer", "Header navigation overlaps logo below 768px"): issue["assignee"] = me
        job = imp("POST", f"repositories/{rid}/import/issues", {"issue": issue, "comments": []})
        for _ in range(20):
            time.sleep(1.5); st = imp("GET", f"repositories/{rid}/import/issues/{job['id']}")
            if st["status"] != "pending": break
        if st["status"] != "imported": raise SystemExit(f"import failed for {r['key']}: {st}")
        num = int(st["issue_url"].rsplit("/", 1)[1])
        i = rest("PATCH", f"{R}/issues/{num}", {"type": NATIVE_TYPE[r["type"]]}, ok_fail=True)
        if "_error" in i: i = rest("GET", f"{R}/issues/{num}")
        iss[r["key"]] = {"number": num, "id": i["id"], "node_id": i["node_id"]}; save()
    print(f"imported: {len(iss)}/{len(all_items())}")

def step_retire():
    """Removes the superseded items from the project (issues themselves are left in the repo)."""
    old = json.load(open(os.environ["OLD_STATE"])); gone = state.setdefault("retired", [])
    ids = [v["id"] for v in old.get("items", {}).values()] + os.environ.get("EXTRA_ITEMS", "").split()
    for iid in ids:
        if out_of_time(): break
        if not iid or iid in gone: continue
        gql("mutation($p:ID!,$i:ID!){deleteProjectV2Item(input:{projectId:$p,itemId:$i}){deletedItemId}}", {"p": state["project_id"], "i": iid})
        gone.append(iid); save()
    print(f"removed from project: {len(gone)}/{len(ids)}")

{"import": step_import, "retire": step_retire, "repo": step_repo, "project": step_project, "issues": step_issues, "items": step_items, "links": step_links}[sys.argv[1]]()
