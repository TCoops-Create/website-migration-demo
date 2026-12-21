# Website Migration Demo

Placeholder repository backing the **Website Migration (Demo)** GitHub Project. It holds no application code. It exists to show how backlog, sprints, roadmap and reporting for a website migration can be managed with GitHub Issues and Projects.

All issues, dates and names are sample data.

## What is here
- `.github/ISSUE_TEMPLATE/` – forms for Epic, Story, Bug and Risk
- `docs/project-readme.md` – how the project board is organised
- `scripts/backlog.py` – the sample backlog as data
- `scripts/seed.py` – creates labels, milestones, the project, fields and issues from that data

## Re-using this for a real project
1. Edit `scripts/backlog.py` (org, repo, sprints, epics, items).
2. Create an empty repo, then run `python3 scripts/seed.py repo`, `project`, `issues`, `items`, `links` in order (requires the GitHub CLI with `repo` and `project` scopes).
3. Views and Insights charts are created in the Projects UI.
