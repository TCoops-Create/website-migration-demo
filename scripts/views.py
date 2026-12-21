#!/usr/bin/env python3
"""Creates the project views (name, layout, filter, visible fields). Grouping, sorting and
roadmap date settings are not exposed by the API and are set in the UI."""
import json, os, subprocess, sys
GH = os.environ.get("GH", "gh"); here = os.path.dirname(__file__)
state = json.load(open(os.path.join(here, "state.json"))); F = state["fields"]; P = state["project_id"]
def gql(q, v=None):
    r = subprocess.run([GH, "api", "graphql", "--input", "-"], input=json.dumps({"query": q, "variables": v or {}}), capture_output=True, text=True)
    d = json.loads(r.stdout)
    if d.get("errors"): raise SystemExit(r.stdout[:1500])
    return d["data"]
VIEWS = [
 ("Product backlog", "TABLE_LAYOUT", "-status:Done -work-type:Epic,Risk", ["Title", "Work type", "Status", "Priority", "Estimate", "Sprint", "Workstream", "Parent issue", "Team"]),
 ("Current sprint", "BOARD_LAYOUT", "sprint:@current", ["Title", "Assignees", "Work type", "Priority", "Estimate", "Team"]),
 ("Sprint planning", "TABLE_LAYOUT", "sprint:@current,@next -work-type:Epic", ["Title", "Status", "Sprint", "Estimate", "Priority", "Team", "Assignees", "Parent issue"]),
 ("Roadmap", "ROADMAP_LAYOUT", "work-type:Epic", ["Title", "Status", "Phase", "Sub-issues progress"]),
 ("Epics", "TABLE_LAYOUT", "work-type:Epic", ["Title", "Status", "Sub-issues progress", "Phase", "Workstream", "Milestone", "Start date", "Target date"]),
 ("By workstream", "BOARD_LAYOUT", "-work-type:Epic -status:Done", ["Title", "Status", "Priority", "Sprint", "Estimate"]),
 ("Risks and blockers", "TABLE_LAYOUT", "label:risk,blocked", ["Title", "Work type", "Status", "Risk level", "Priority", "Assignees", "Workstream", "Parent issue"]),
 ("Bug triage", "BOARD_LAYOUT", "work-type:Bug", ["Title", "Priority", "Sprint", "Assignees", "Parent issue"]),
 ("My items", "TABLE_LAYOUT", "assignee:@me -status:Done", ["Title", "Work type", "Status", "Priority", "Sprint", "Target date"]),
 ("All items", "TABLE_LAYOUT", "", ["Title", "Work type", "Status", "Priority", "Estimate", "Sprint", "Workstream", "Phase", "Team", "Milestone", "Assignees", "Start date", "Target date"]),
]
existing = {v["name"]: v["id"] for v in gql("query($p:ID!){node(id:$p){...on ProjectV2{views(first:30){nodes{id name}}}}}", {"p": P})["node"]["views"]["nodes"]}
for i, (name, layout, flt, fields) in enumerate(VIEWS):
    cfg = None if layout == "ROADMAP_LAYOUT" else {"visibleFieldIds": [F[f]["id"] for f in fields]}
    vid = existing.get(name) or (existing.pop("View 1", None) if i == 0 else None)
    if not vid:
        vid = gql("mutation($p:ID!,$n:String!,$l:ProjectV2ViewLayout!,$c:ProjectV2ViewConfigurationInput){createProjectV2View(input:{projectId:$p,name:$n,layout:$l,configuration:$c}){projectV2View{id}}}", {"p": P, "n": name, "l": layout, "c": cfg})["createProjectV2View"]["projectV2View"]["id"]
    gql("mutation($v:ID!,$n:String!,$l:ProjectV2ViewLayout!,$f:String!,$c:ProjectV2ViewConfigurationInput){updateProjectV2View(input:{viewId:$v,name:$n,layout:$l,filter:$f,configuration:$c}){projectV2View{id}}}", {"v": vid, "n": name, "l": layout, "f": flt, "c": cfg})
for v in gql("query($p:ID!){node(id:$p){...on ProjectV2{views(first:30){nodes{number name layout filter}}}}}", {"p": P})["node"]["views"]["nodes"]: print(v)
