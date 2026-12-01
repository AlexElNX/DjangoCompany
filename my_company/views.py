from django.shortcuts import render
from entities.Employee import *
def home(request, _=None):
    return render(request, "home.html")

def news(request, _=None):
    return render(request, "news.html")


RAW_EMPLOYEES = [
    ("Jon Snow", "Chief Executive Officer", "Leads global strategy, crisis resilience, and cross-division alignment across all engineering regions.", "exec"),
    ("Daenerys Targaryen", "Chairwoman & Co-CEO", "Drives aggressive market expansion, global infrastructure scaling, and flagship platform launches.", "exec"),
    ("Tyrion Lannister", "Chief Operating Officer", "Architects operational diplomacy, enterprise partnerships, and resource allocation under tight deadlines.", "exec"),
    ("Tywin Lannister", "Chief Financial Officer", "Oversees capital discipline, long-term M&A strategy, and corporate governance.", "exec"),
    ("Cersei Lannister", "VP of Corporate Strategy", "Directs competitive positioning, executive board relations, and high-stakes enterprise negotiations.", "exec"),
    ("Jaime Lannister", "Chief Security Officer", "Commands physical and perimeter security operations, executive protection, and rapid incident response.", "exec"),
    ("Eddard Stark", "Chief Ethics & Governance Officer", "Enforces strict compliance standards, internal accountability, and zero-compromise audit integrity.", "exec"),
    ("Samwell Tarly", "Chief Technology & Research Officer", "Heads R&D knowledge bases, archival data systems, and technical documentation standards.", "exec"),
    ("Barristan Selmy", "VP of Infrastructure Defense", "Mentors senior security engineers and maintains veteran operational reliability across core clusters.", "exec"),
    ("Sandor Clegane", "Director of Site Reliability", "Eliminates production bottlenecks and keeps mission-critical servers alive under extreme load.", "exec"),
    ("Varys", "VP of Threat Intelligence", "Manages global telemetry networks, early-warning risk detection, and external market intelligence.", "exec"),
    ("Petyr Baelish", "VP of Business Development", "Structures complex commercial deals, strategic alliances, and high-margin revenue channels.", "exec"),
    ("Arya Stark", "VP of Penetration Testing", "Leads red-team offensive security audits and zero-day vulnerability hunting across internal APIs.", "exec"),
    ("Sansa Stark", "VP of Regional Operations", "Oversees regional office logistics, supply chain continuity, and stakeholder coordination.", "exec"),
    ("Jorah Mormont", "VP of Global Delivery", "Coordinates international client deployments and cross-border engineering field teams.", "exec"),
    ("Davos Seaworth", "Director of Strategic Analytics", "Provides pragmatic operational forecasting, logistics routing, and candid executive advisory.", "exec"),
    ("Brienne of Tarth", "Director of Field Engineering", "Ensures SLA commitments are fulfilled to the letter across high-priority enterprise accounts.", "exec"),
    ("Stannis Baratheon", "Director of Compliance & Risk", "Enforces strict regulatory adherence, release checklists, and zero-tolerance policy audits.", "exec"),

    ("Walter White", "Principal Systems Chemist & Architect", "Designs ultra-pure, 99.1% deterministic data processing pipelines and core algorithms.", "division"),
    ("Saul Goodman", "General Counsel", "Handles creative contract structuring, regulatory loopholes, and rapid dispute resolution.", "division"),
    ("Mike Ehrmantraut", "Head of Corporate Security", "Runs background vetting, operational cleanups, and no-nonsense risk mitigation.", "division"),
    ("Gustavo Fring", "Director of Supply Chain", "Maintains spotless distribution logistics, vendor discipline, and seamless operational cover.", "division"),
    ("Sherlock Holmes", "Lead Root-Cause Investigator", "Solves impossible production bugs and distributed system anomalies from minimal log traces.", "division"),
    ("John Watson", "Technical Incident Coordinator", "Documents post-mortems, coordinates emergency war rooms, and keeps diagnostics grounded.", "division"),
    ("Thomas Shelby", "Head of Acquisitions & Expansion", "Executes high-stakes expansion plans, strategic takeovers, and long-horizon market moves.", "division"),
    ("Gregory House", "Lead Diagnostics Architect", "Diagnoses rare multi-service failures when standard monitoring insists everything is fine.", "division"),
    ("Elliot Alderson", "Principal Cybersecurity Engineer", "Hardens kernel security, audits encryption layers, and monitors network intrusion vectors.", "division"),
    ("Sheldon Cooper", "Senior Distributed Systems Theorist", "Optimizes theoretical throughput, formal specifications, and strict engineering protocols.", "division"),
    ("Michael Scott", "Regional Branch Manager", "Boosts team morale through unorthodox all-hands meetings and relentless client enthusiasm.", "division"),
    ("Dwight Schrute", "Assistant to the Regional Manager", "Enforces office readiness drills, asset tracking, and maximum productivity quotas.", "division"),
    ("Harvey Specter", "Enterprise Account Strategist", "Closes flagship enterprise contracts before competitors even schedule discovery calls.", "division"),
    ("Mike Ross", "Principal Documentation & IP Analyst", "Retains complete recall of every API spec, patent filing, and legacy codebase commit.", "division"),
    ("Tony Soprano", "Director of Executive Operations", "Resolves vendor bottlenecks and keeps regional waste-management infrastructure running smoothly.", "division"),
    ("Dexter Morgan", "Senior Forensic Data Analyst", "Isolates corrupted data records and traces anomalous patterns with surgical precision.", "division"),
    ("Geralt of Rivia", "Senior Legacy Incident Specialist", "Hunts down monstrous legacy monolith bugs that standard engineering teams refuse to touch.", "division"),
    ("Yennefer of Vengerberg", "Principal AI & Magic-Systems Engineer", "Builds high-output inference pipelines and transforms raw compute into production capabilities.", "division"),
    ("Din Djarin", "Lead Edge Deployment Specialist", "Delivers mission-critical hardware nodes to remote environments with zero deviation from protocol.", "division"),
    ("Tony Stark", "Senior Systems & Hardware Engineer", "Prototypes custom silicon accelerators, autonomous defense tooling, and next-gen UIs.", "division"),
    ("Billy Butcher", "Director of Counter-Threat Ops", "Audits over-privileged internal services and keeps rogue subsystems in check.", "division"),
    ("Chandler Bing", "Principal Quantitative Analyst", "Manages statistical reconfiguration and data-driven business metrics across quarterly reports.", "division"),
    ("Logan Roy", "Head of Media & Board Relations", "Steers high-level media conglomerates, investor narratives, and decisive executive pivots.", "division"),
    ("Fox Mulder", "Lead Data Telemetry Investigator", "Investigates unexplained network traffic spikes and edge-case anomalies hidden in deep logs.", "division"),
    ("Dana Scully", "Principal Validation & QA Lead", "Applies rigorous scientific verification and reproducible benchmarking to every release.", "division"),
    ("Jesse Pinkman", "Senior Full-Stack Engineer", "Scales high-throughput execution pipelines and ships rapid frontend prototypes on demand.", "division"),
    ("Kim Wexler", "Lead Product Operations Manager", "Aligns product delivery milestones, compliance reviews, and cross-functional execution.", "division"),
    ("Joel Miller", "Director of Field Resilience", "Maintains critical infrastructure under harsh conditions and leads disaster-recovery migrations.", "division"),
    ("Wednesday Addams", "Senior Frontend & Product Designer", "Crafts dark-mode user interfaces, sharp typography, and zero-fluff user experiences.", "division"),
    ("Ted Lasso", "VP of People & Team Culture", "Builds high-trust engineering teams, onboarding mentorship, and resilient team morale.", "division"),
    ("Eleven", "Principal Anomaly & Chaos Engineer", "Stress-tests cross-dimension network boundaries and isolates catastrophic memory leaks.", "division"),
    ("Ragnar Lothbrok", "Director of Global Expansion", "Pioneers uncharted cloud regions and leads high-velocity engineering expeditions.", "division"),
]
def management(request, _=None):
    employees = [Employee(*item) for item in RAW_EMPLOYEES]
    exec_team = [emp for emp in employees if emp.is_exec]
    division_team = [emp for emp in employees if not emp.is_exec]

    context = {
        "page_meta": {
            "kicker": "Leadership & Roster",
            "subtitle": "Executive leadership, directors, and engineering specialists driving Vanguard Systems.",
        },
        "roster": {
            "all": employees,
            "exec": exec_team,
            "division": division_team,
            "sections": [
                {
                    "id": "roster-exec",
                    "title": "Executive Board & Senior Leadership",
                    "items": exec_team,
                    "is_exec_section": True,
                },
                {
                    "id": "roster-division",
                    "title": "Engineering, Product, Legal & Operations Division",
                    "items": division_team,
                    "is_exec_section": False,
                },
            ],
        },
    }
    return render(request, "management.html", context)

def about(request, _=None):
    return render(request, "about.html")

def contacts(request, _=None):
    return render(request, "contacts.html")


def contacts_us(request, _=None):
    return render(request, "contacts.html", {"country": "United States"})

def contacts_ca(request, _=None):
    return render(request, "contacts.html", {"country": "Canada"})

def contacts_au(request, _=None):
    return render(request, "contacts.html", {"country": "Australia"})


def error_404_view(request, exception):
    return render(request, '404.html')