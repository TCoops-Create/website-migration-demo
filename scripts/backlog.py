"""Sample backlog for the Website Migration demo. Edit and re-run seed.py to rebuild."""
ORG = "TCoops-Create"
REPO = "website-migration-demo"
REPO_OWNER = "xtcoops-yyc"  # repo owner; the project stays under ORG
PROJECT_TITLE = "Website Migration (Demo)"

SPRINTS = [  # title, start date (2-week sprints)
    ("Sprint 1", "2026-11-09"), ("Sprint 2", "2026-11-23"), ("Sprint 3", "2026-12-07"),
    ("Sprint 4", "2026-12-21"), ("Sprint 5", "2027-01-04"), ("Sprint 6", "2027-01-18"),
    ("Sprint 7", "2027-02-01"), ("Sprint 8", "2027-02-15"), ("Sprint 9", "2027-03-01"),
    ("Sprint 10", "2027-03-15"),
]
SPRINT_END = {1: "2026-11-22", 2: "2026-12-06", 3: "2026-12-20", 4: "2027-01-03", 5: "2027-01-17",
              6: "2027-01-31", 7: "2027-02-14", 8: "2027-02-28", 9: "2027-03-14", 10: "2027-03-28"}

MILESTONES = [  # title, due, description
    ("M1 Discovery complete", "2026-12-06", "Scope, KPIs, audit and technical discovery signed off."),
    ("M2 IA and design sign-off", "2027-01-17", "Sitemap, taxonomy and core template designs approved."),
    ("M3 Build complete", "2027-02-14", "Templates, integrations and migration tooling ready."),
    ("M4 Content freeze", "2027-02-28", "Legacy site frozen; migrated content signed off by owners."),
    ("M5 UAT sign-off", "2027-03-14", "QA, accessibility, security and UAT passed."),
    ("M6 Go-live and hypercare", "2027-03-28", "DNS cutover complete; hypercare underway."),
]

LABELS = [  # name, colour, description
    ("epic", "5319e7", "Large body of work broken into stories"),
    ("story", "0e8a16", "User-facing unit of work"),
    ("task", "c5def5", "Technical or enabling task"),
    ("spike", "fbca04", "Time-boxed investigation"),
    ("bug", "d73a4a", "Defect"),
    ("risk", "b60205", "Risk or issue to manage"),
    ("blocked", "000000", "Cannot progress until a dependency clears"),
    ("needs-refinement", "ededed", "Not yet ready for sprint planning"),
    ("accessibility", "1d76db", "WCAG / inclusive design"),
    ("seo", "bfd4f2", "Search visibility and redirects"),
    ("content", "f9d0c4", "Content authoring or migration"),
]

# Epics: key, title, workstream, phase, priority, status, start, target, milestone idx, summary
EPICS = [
    ("E1", "Discovery and migration planning", "Discovery & Planning", "1 Discover", "P1", "Done", "2026-11-09", "2026-12-06", 0,
     "Agree why we are migrating, what is in scope and how success is measured."),
    ("E2", "Content audit and inventory", "Content & IA", "1 Discover", "P0", "Done", "2026-11-09", "2026-12-20", 0,
     "Know every page, document and asset on the legacy site and decide what happens to each."),
    ("E3", "Information architecture and navigation", "Content & IA", "2 Define", "P0", "In progress", "2026-11-23", "2027-01-03", 1,
     "Design a sitemap, navigation and content model that fit audience needs."),
    ("E4", "UX and design system", "UX & Design", "2 Define", "P0", "In progress", "2026-11-23", "2027-01-17", 1,
     "Create accessible, on-brand templates and a reusable component library."),
    ("E5", "CMS platform and template build", "Platform & Build", "3 Build", "P0", "In progress", "2026-12-07", "2027-02-14", 2,
     "Stand up the new CMS and build the templates and components authors will use."),
    ("E6", "Integrations", "Integrations", "3 Build", "P1", "In progress", "2026-12-21", "2027-02-14", 2,
     "Connect search, forms, analytics, consent and identity to the new platform."),
    ("E7", "Content migration", "Content & IA", "4 Migrate", "P0", "Ready", "2027-01-04", "2027-02-28", 3,
     "Move approved content into the new CMS with quality checks and owner sign-off."),
    ("E8", "SEO, redirects and URL strategy", "SEO & Redirects", "4 Migrate", "P0", "In progress", "2026-12-21", "2027-02-28", 3,
     "Protect search rankings and inbound links through the move."),
    ("E9", "QA, accessibility and UAT", "QA & Accessibility", "5 Launch", "P0", "Backlog", "2027-01-18", "2027-03-14", 4,
     "Prove the new site works, is accessible and is accepted by the business."),
    ("E10", "Cutover, launch and hypercare", "Cutover & Hypercare", "5 Launch", "P0", "Backlog", "2027-02-15", "2027-03-28", 5,
     "Switch over safely, watch closely and stabilise after launch."),
    ("E11", "Governance, training and change management", "Governance & Training", "5 Launch", "P1", "Backlog", "2027-01-04", "2027-03-14", 4,
     "Make sure authors and owners can run the new site well after launch."),
]

# Items: type, title, epic, priority, estimate, sprint (None = unscheduled), status, team, summary
S, T, K = "Story", "Task", "Spike"
ITEMS = [
 (S,"Stakeholder interviews and goals workshop","E1","P1",5,1,"Done","BA","Capture business goals, pain points and constraints from each business unit."),
 (S,"Define migration scope and success metrics","E1","P0",3,1,"Done","PM","Agree in-scope sites, sections and the KPIs that define a successful migration."),
 (S,"Baseline current-site analytics and performance","E1","P1",3,1,"Done","Analytics","Record traffic, top pages, conversions and Core Web Vitals before any change."),
 (T,"Set up RACI and governance cadence","E1","P2",2,1,"Done","PM","Publish roles, decision rights and the meeting rhythm for the programme."),
 (S,"Technical discovery of legacy CMS and hosting","E1","P1",5,2,"Done","Dev","Document legacy platform, integrations, export options and hosting constraints."),
 (K,"Evaluate automated vs manual migration tooling","E1","P1",3,2,"Done","Dev","Time-boxed comparison of scripted export/import against manual rebuild."),
 (S,"Crawl and inventory all existing URLs","E2","P0",5,1,"Done","SEO","Produce the full URL inventory with status codes, traffic and inbound links."),
 (S,"Content audit: keep, rewrite, merge or retire","E2","P0",8,2,"Done","Content","Assign a disposition to every page so only valuable content is migrated."),
 (S,"Identify content owners per section","E2","P1",3,2,"Done","Content","Name an accountable owner for every section of the site."),
 (S,"Inventory documents, PDFs and media assets","E2","P2",5,3,"Done","Content","List files with size, age, usage and accessibility status."),
 (T,"Publish audit dashboard for stakeholders","E2","P2",2,3,"Done","Analytics","Share audit results in a self-serve dashboard."),
 (S,"Card sort and tree test with target audiences","E3","P1",5,2,"Done","UX","Test how real users group and find content."),
 (S,"Draft new sitemap and top-level navigation","E3","P0",5,3,"Done","UX","Propose the new structure based on research and audit findings."),
 (S,"Define content types and taxonomy model","E3","P0",8,3,"Done","BA","Specify content types, fields and tagging needed by templates and search."),
 (S,"Validate IA with stakeholders and sign off","E3","P1",3,4,"In review","UX","Walk stakeholders through the sitemap and capture formal approval."),
 (S,"Map legacy sections to the new IA","E3","P1",5,4,"In progress","Content","Record where every kept page will live in the new structure."),
 (S,"Define design principles and brand alignment","E4","P1",3,2,"Done","UX","Agree visual direction with brand and communications."),
 (S,"Wireframes for core templates","E4","P0",8,3,"Done","UX","Low-fidelity layouts for home, landing, article and search results."),
 (S,"Build component library in the design tool","E4","P1",8,4,"In progress","UX","Reusable, documented components that map one-to-one to CMS components."),
 (S,"High-fidelity designs for home and landing pages","E4","P0",5,4,"In progress","UX","Final visual designs ready for build."),
 (S,"Responsive and mobile navigation patterns","E4","P1",5,5,"Ready","UX","Navigation that works from 320px to wide desktop."),
 (S,"Accessibility review of designs (WCAG 2.2 AA)","E4","P0",3,5,"Ready","QA","Check contrast, focus order and target sizes before build."),
 (S,"Provision CMS environments (dev, test, prod)","E5","P0",5,3,"Done","Dev","Stand up environments with access controls and backups."),
 (S,"Set up CI/CD pipeline and branching strategy","E5","P1",5,3,"Done","Dev","Automated build, test and deploy from pull requests."),
 (S,"Build base theme and global header and footer","E5","P0",8,4,"In progress","Dev","Site-wide chrome built from the design system."),
 (S,"Build article and news templates","E5","P1",5,4,"Ready","Dev","Templates for long-form articles, news and media releases."),
 (S,"Build landing page template with flexible components","E5","P0",8,5,"Ready","Dev","Authors can compose landing pages from approved components."),
 (S,"Configure roles, permissions and editorial workflow","E5","P1",5,5,"Ready","Dev","Draft, review and publish workflow with section-level permissions."),
 (S,"Build media library and document handling","E5","P2",5,6,"Backlog","Dev","Central library with metadata, alt text and versioning."),
 (S,"Multilingual (EN/FR) content support","E5","P1",8,6,"Backlog","Dev","Language switching, translation workflow and hreflang."),
 (S,"Performance budget, caching and CDN configuration","E5","P1",5,7,"Backlog","Dev","Meet Core Web Vitals targets on key templates."),
 (S,"Implement analytics and tag management","E6","P0",5,5,"Ready","Analytics","Tracking parity with the legacy site plus the new KPI events."),
 (S,"Cookie consent and privacy compliance","E6","P0",3,5,"Ready","Dev","Consent banner wired to tag management; privacy review passed."),
 (K,"SSO for CMS editors","E6","P2",3,4,"Blocked","Dev","Confirm the identity provider approach for editor sign-in."),
 (S,"Integrate site search","E6","P1",8,6,"Backlog","Dev","Search with filters driven by the taxonomy."),
 (S,"Migrate web forms and routing rules","E6","P1",5,6,"Backlog","Dev","Rebuild forms with spam protection and correct routing."),
 (S,"Integrate careers feed and third-party embeds","E6","P2",5,7,"Backlog","Dev","Reconnect external feeds and approved embeds."),
 (S,"Build migration scripts for structured content","E7","P0",8,5,"Ready","Dev","Repeatable scripted import for news, articles and people pages."),
 (S,"Pilot migration: one section end to end","E7","P0",5,6,"Backlog","Content","Prove the process on one section before scaling."),
 (S,"Bulk migrate news and articles","E7","P1",8,7,"Backlog","Dev","Run the scripted migration for high-volume content types."),
 (S,"Manually rebuild high-value landing pages","E7","P1",8,7,"Backlog","Content","Hand-build top landing pages in the new components."),
 (S,"Content freeze plan and editor communications","E7","P1",3,7,"Backlog","PM","Agree freeze dates and tell editors what changes and when."),
 (S,"Migrate documents and media with metadata","E7","P2",5,8,"Backlog","Content","Move kept files with titles, alt text and correct links."),
 (S,"Content QA and owner sign-off per section","E7","P0",8,8,"Backlog","Content","Each owner reviews and approves their migrated section."),
 (S,"Define URL structure and naming conventions","E8","P0",3,4,"Done","SEO","Rules for clean, stable, human-readable URLs."),
 (S,"Build 301 redirect map from the URL inventory","E8","P0",8,6,"Backlog","SEO","Every legacy URL with traffic or links has a destination."),
 (S,"Metadata, canonical tags and structured data","E8","P1",5,7,"Backlog","SEO","Titles, descriptions, canonicals and schema on all templates."),
 (S,"XML sitemaps and robots.txt","E8","P2",2,8,"Backlog","SEO","Generated sitemaps and correct crawl directives per environment."),
 (S,"Test redirects in staging","E8","P0",5,8,"Backlog","QA","Automated check that every mapped URL resolves in one hop."),
 (S,"Define test strategy and UAT plan","E9","P1",3,6,"Backlog","QA","Scope, environments, entry and exit criteria and UAT participants."),
 (S,"Cross-browser and device testing","E9","P1",5,8,"Backlog","QA","Verify key journeys on the supported browser and device matrix."),
 (S,"Accessibility audit (WCAG 2.2 AA)","E9","P0",5,8,"Backlog","QA","Automated and manual audit with assistive technology."),
 (S,"Performance and load testing","E9","P1",5,9,"Backlog","QA","Confirm the site meets targets at peak traffic."),
 (S,"Security and penetration test","E9","P0",5,9,"Backlog","Dev","Independent test with all high findings remediated."),
 (S,"UAT execution and sign-off","E9","P0",8,9,"Backlog","BA","Business users run scripted scenarios and sign off."),
 (S,"Cutover runbook and rollback plan","E10","P0",5,8,"Backlog","PM","Step-by-step launch plan with owners, timings and rollback triggers."),
 (S,"Launch rehearsal (dry run)","E10","P0",5,9,"Backlog","Dev","Practise the full cutover in a production-like environment."),
 (S,"DNS switch and go-live","E10","P0",3,10,"Backlog","Dev","Execute the runbook and move traffic to the new site."),
 (S,"Post-launch monitoring: 404s, rankings and traffic","E10","P0",5,10,"Backlog","SEO","Daily checks against the baseline for the first two weeks."),
 (S,"Hypercare support and defect triage","E10","P1",5,10,"Backlog","PM","Daily triage with a fast path for launch defects."),
 (S,"Decommission the legacy site","E10","P2",3,None,"Backlog","Dev","Archive and retire legacy infrastructure after the retention period."),
 (S,"Stakeholder communications plan","E11","P2",3,5,"Ready","PM","Who needs to know what, when and through which channel."),
 (S,"Editorial guidelines and governance model","E11","P1",5,6,"Backlog","Content","Standards and ownership rules that keep content healthy."),
 (S,"CMS author training sessions","E11","P1",5,9,"Backlog","Content","Role-based training and quick-reference guides for authors."),
 ("Bug","CI pipeline fails intermittently on asset build","E5","P2",2,3,"Done","Dev","Roughly one in five builds fails at the asset compile step."),
 ("Bug","Header navigation overlaps logo below 768px","E5","P1",2,4,"In progress","Dev","Menu items collide with the logo on tablet widths."),
 ("Bug","Legacy PDF links return 404 in the test environment","E7","P1",3,4,"Ready","Dev","Document links in pilot content point at legacy paths."),
 ("Bug","French characters corrupted in migrated article titles","E7","P0",3,5,"Ready","Dev","Accented characters show as replacement characters after import."),
 ("Bug","Search index includes retired pages","E6","P2",2,None,"Backlog","Dev","Pages marked retire in the audit still appear in search results."),
 ("Risk","Content owners unavailable during the freeze window","E7","P1",None,None,"In progress","PM","Owner sign-off could slip the content freeze milestone."),
 ("Risk","SEO traffic loss after launch from missed redirects","E8","P0",None,None,"Ready","SEO","Unmapped URLs would lose rankings and break inbound links."),
 ("Risk","Legacy CMS export quality is unknown","E1","P2",None,None,"Done","Dev","Poor export quality would force more manual migration."),
 ("Risk","Security review may delay SSO integration","E6","P1",None,None,"In progress","Dev","Identity provider change needs security sign-off with a long lead time."),
 ("Risk","Scope creep from new feature requests during migration","E1","P1",None,None,"Ready","PM","New asks during migration threaten the launch date."),
]
RISK_LEVEL = {"Content owners unavailable during the freeze window": "High",
              "SEO traffic loss after launch from missed redirects": "High",
              "Legacy CMS export quality is unknown": "Low",
              "Security review may delay SSO integration": "Medium",
              "Scope creep from new feature requests during migration": "Medium"}

# blocked item title -> blocking item title
DEPENDENCIES = [
    ("Build 301 redirect map from the URL inventory", "Define URL structure and naming conventions"),
    ("Pilot migration: one section end to end", "Build migration scripts for structured content"),
    ("Bulk migrate news and articles", "Pilot migration: one section end to end"),
    ("Test redirects in staging", "Build 301 redirect map from the URL inventory"),
    ("DNS switch and go-live", "UAT execution and sign-off"),
    ("DNS switch and go-live", "Launch rehearsal (dry run)"),
    ("SSO for CMS editors", "Security review may delay SSO integration"),
    ("Build landing page template with flexible components", "Build component library in the design tool"),
]

AC = {  # acceptance criteria by workstream
 "Discovery & Planning": ["Findings documented and shared with the steering group", "Open questions and decisions logged", "Sponsor has reviewed and accepted the output"],
 "Content & IA": ["Output recorded in the shared content inventory", "Section owners have reviewed their areas", "Exceptions and open decisions are listed"],
 "UX & Design": ["Designs cover mobile, tablet and desktop", "Reviewed against WCAG 2.2 AA", "Approved by the design lead and product owner"],
 "Platform & Build": ["Deployed to the test environment through CI/CD", "Meets the agreed performance budget", "Authoring steps documented for editors"],
 "Integrations": ["Works end to end in the test environment", "Failure and fallback behaviour defined", "Privacy and security review passed"],
 "SEO & Redirects": ["Validated against the URL inventory", "No redirect chains or loops", "Reviewed by the SEO lead"],
 "QA & Accessibility": ["Test evidence attached", "All critical and high defects resolved or accepted", "Sign-off recorded"],
 "Cutover & Hypercare": ["Owner and timing confirmed for every step", "Rollback path tested", "Communications sent to stakeholders"],
 "Governance & Training": ["Reviewed by communications and content leads", "Published where authors can find it", "Feedback loop in place"],
}

# Start/target dates for items that are not in a sprint, so they still plot on the roadmap
UNSCHEDULED_DATES = {
    "Decommission the legacy site": ("2027-03-29", "2027-04-16"),
    "Search index includes retired pages": ("2027-02-01", "2027-02-14"),
    "Content owners unavailable during the freeze window": ("2027-02-01", "2027-02-28"),
    "SEO traffic loss after launch from missed redirects": ("2027-01-18", "2027-03-28"),
    "Legacy CMS export quality is unknown": ("2026-11-09", "2026-12-04"),
    "Security review may delay SSO integration": ("2026-12-21", "2027-01-31"),
    "Scope creep from new feature requests during migration": ("2026-12-07", "2027-02-14"),
}
