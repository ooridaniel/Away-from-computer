"""Build tailored one-page CVs (HTML -> PDF) for each target role.

All claims are taken from Daniel's published CV (danielori.website/resume) and
portfolio case studies. Nothing here adds metrics or tools that aren't in those sources.
Run:  python3 build_cvs.py   (needs Playwright + Chromium for the PDF step)
"""
import html, pathlib, subprocess, json

OUT = pathlib.Path(__file__).parent

CONTACT = [
    "oridaniel97@gmail.com",
    "+44 7466 844813",
    "Liverpool, UK · Remote / hybrid",
    "danielori.website",
    "linkedin.com/in/daniel-ori-793020b0",
]

EDUCATION = [
    ("MA Immersive Media", "Liverpool John Moores University · 2026–2027 · in progress"),
    ("BSc Computer Science", "Covenant University · 2016"),
]
CREDENTIALS = [
    "Product Design by Google – Udacity (2023)",
    "Foundations of UX Design – Coursera (2022)",
    "Figma for UI/UX – Udemy (2022)",
    "Webflow 101 & 21-Day Design Portfolio – Webflow (2024)",
]

ROLES = {
    "01-octopus-ev-digital-designer": {
        "target": "Digital Designer (Labs) · Octopus Electric Vehicles",
        "headline": "Product & digital designer · 8+ years taking ideas from concept to testable prototype",
        "profile": [
            "Research-led designer who moves quickly from an early idea to a responsive, testable web prototype, then iterates on what customers actually do.",
            "Comfortable outside pure design: graphic design roots (Adobe CC), hands-on HTML/CSS/JavaScript, Webflow and Framer for working builds.",
            "Used to fast, exploratory work. Led design on CTCare, a concept that won Cavista's 2024 internal hackathon and moved into production development.",
        ],
        "skills": [
            ("Rapid prototyping", "Figma prototypes, Webflow/Framer builds, HTML/CSS/JS"),
            ("Research & testing", "Customer interviews, usability testing, A/B testing, field visits"),
            ("Responsive web", "Marketing sites, product pages, campaign and supporting print assets"),
            ("Delivery", "Close engineering partnership, async documentation, clear rationale"),
        ],
        "tools": "Figma · FigJam · Miro · Webflow · Framer · Adobe CC · HTML/CSS · JavaScript",
        "experience": [
            ("Babban Gona", "Senior Product Designer", "Jan 2025 – Present", [
                "Design payment workflows, internal tools and AI-assisted products. I prototype single and batch payment flows and the test variants for each before anything goes to build.",
                "Build reusable interface patterns with product and engineering, from problem framing through to handoff.",
            ]),
            ("Cavista (Axxess Global Partner)", "Senior UI/UX Designer", "Apr 2023 – Present", [
                "Led product design for CTCare, the winning concept at Cavista's 2024 internal hackathon. It went from rapid concept to production development.",
                "Lead Designer on the Axxess website redesign. Used conference feedback, a content inventory and competitor review to set a clearer homepage story and a reusable page system.",
            ]),
            ("Figorr (cold-chain marketplace)", "Lead Product Designer", "2023 – Ongoing", [
                "Interviewed 15 facility owners and 20 customers and ran 5 field visits. Turned the findings into three connected portals covering 500+ screens and states over 7 iterations.",
            ]),
            ("uLesson Group (for Miva University)", "Web Designer", "Jun 2023 – Mar 2024", [
                "Helped deliver Miva University's first official website before launch, working closely with engineering.",
            ]),
            ("FlexiSAF Edusoft · Rosabon Financial Services", "Product Designer · UI/UX Designer", "2017 – 2022", [
                "Explored, tested and refined education and financial products across web and mobile with wireframes, prototypes and early concepts.",
            ]),
        ],
    },
    "02-lloyds-ux-designer-ftc": {
        "target": "UX Designer (12-month FTC) · Lloyds Banking Group",
        "headline": "Senior UX / product designer · 8+ years in payments, financial services and regulated products",
        "profile": [
            "Turn complex business processes, policy and approval rules into clear user flows, information architecture and interaction patterns that engineers can build.",
            "Build interactive prototypes that connect screens, states and logic, so teams can test value and usability before build.",
            "Design AI-assisted products and reusable design-system patterns. Keep accessibility, failure states and accountability visible throughout.",
        ],
        "skills": [
            ("Regulated journeys", "Payments, maker/checker approvals, audit trails, exception handling"),
            ("Interaction design", "User flows, IA, interface design, high-fidelity Figma prototypes"),
            ("Evidence", "Interviews, usability testing, A/B testing, success criteria"),
            ("Systems", "Shared Figma libraries, tokens, components, design QA and handoff"),
        ],
        "tools": "Figma (libraries, prototyping) · FigJam · Miro · Webflow · Framer · HTML/CSS · JavaScript",
        "experience": [
            ("Babban Gona", "Senior Product Designer", "Jan 2025 – Present", [
                "Designed AFaaS, an eight-module payment portal covering instant, member and float payments, payment groups, history, an approval queue and an audit log.",
                "Replaced a single all-powerful finance role with a maker/controller model. Added actionable exception states (clean, flagged, invalid, blocked) so problems in large batches are hard to miss.",
                "Prototyped single and batch flows with test variants. Delivered reusable components and handoff to engineering. Also design internal tools and AI-assisted products.",
            ]),
            ("Cavista (Axxess Global Partner)", "Senior UI/UX Designer", "Apr 2023 – Present", [
                "Led product design for CTCare, a leave-management product that won Cavista's 2024 internal hackathon and moved into production development.",
                "Translate healthcare-technology requirements into flows, prototypes and interface specifications that give engineers a clear path to delivery.",
            ]),
            ("Figorr (cold-chain marketplace)", "Lead Product Designer", "2023 – Ongoing", [
                "Designed three connected portals (500+ screens and states) for bookings, payments, documents and live telemetry, underpinned by a token and component system.",
            ]),
            ("Rosabon Financial Services", "UI/UX Designer", "Jul 2017 – Aug 2019", [
                "Designed consumer financial product experiences with product and engineering. Created the documentation behind more consistent implementation.",
            ]),
            ("FlexiSAF Edusoft · uLesson Group", "Product Designer · Web Designer", "2019 – 2024", [
                "Designed education products across web and mobile and helped launch Miva University's first official website.",
            ]),
        ],
    },
    "03-travel-counsellors-ux-designer": {
        "target": "UX Designer · Travel Counsellors (Manchester, hybrid)",
        "headline": "UX / product designer · 8+ years across B2B and B2C platforms, internal tools and booking journeys",
        "profile": [
            "End-to-end UX and UI across desktop, tablet and mobile: research, journeys, IA, prototypes and high-fidelity, component-based design.",
            "Experienced with colleague-facing internal platforms and customer booking flows, including a B2B/B2C marketplace for discovering, booking and monitoring facilities.",
            "Plan and run qualitative research, synthesise it into clear direction and facilitate decisions with product, engineering and business teams.",
        ],
        "skills": [
            ("Research", "Interviews, field visits, usability testing, A/B testing, synthesis"),
            ("UX & UI", "Journeys, task flows, IA, wireframes, responsive and accessible UI"),
            ("Design systems", "Tokens, components and reusable patterns in Figma"),
            ("Collaboration", "Workshops, design reviews, BA/PM/developer partnership"),
        ],
        "tools": "Figma · FigJam · Miro · Webflow · Framer · Adobe CC · HTML/CSS · JavaScript",
        "experience": [
            ("Figorr (cold-chain marketplace)", "Lead Product Designer", "2023 – Ongoing", [
                "Designed a B2B/B2C marketplace where businesses discover, book and monitor cold storage. Three connected portals for customers, facility owners and the operations team, covering 500+ screens and states.",
                "Interviewed 15 owners and 20 customers, ran 5 field visits and mapped regulation. Turned the findings into booking, verification and monitoring journeys over 7 iterations.",
            ]),
            ("Babban Gona", "Senior Product Designer", "Jan 2025 – Present", [
                "Design internal operational tools, payment workflows and AI-assisted products, including an eight-module payment portal with approvals and audit.",
                "Build reusable interface patterns and partner with product, engineering and domain teams from problem framing through to delivery.",
            ]),
            ("Cavista (Axxess Global Partner)", "Senior UI/UX Designer", "Apr 2023 – Present", [
                "Led product design for CTCare, an internal leave-management tool that won the 2024 internal hackathon and moved into production.",
                "Lead Designer on the Axxess website redesign: stakeholder conversations, content inventory and a reusable page system.",
            ]),
            ("FlexiSAF Edusoft · uLesson Group", "Product Designer · Web Designer", "2019 – 2024", [
                "Designed education products across web and mobile. Helped launch Miva University's first official website.",
            ]),
            ("Rosabon Financial Services", "UI/UX Designer", "Jul 2017 – Aug 2019", [
                "Designed financial product experiences and the documentation that supported consistent implementation.",
            ]),
        ],
    },
}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Helvetica Neue', Arial, sans-serif; color: #1b1b1b; font-size: 9.4pt; line-height: 1.38; }
.page { width: 210mm; height: 297mm; padding: 13mm 14mm 11mm; overflow: hidden; }
header { display: flex; justify-content: space-between; border-bottom: 1.5px solid #1b1b1b; padding-bottom: 6mm; }
h1 { font-size: 22pt; margin: 0 0 1.5mm; letter-spacing: -0.3px; }
.headline { font-size: 10.5pt; color: #333; max-width: 115mm; }
.target { font-size: 8pt; text-transform: uppercase; letter-spacing: .8px; color: #6a6a6a; margin-top: 2mm; }
.contact { text-align: right; font-size: 8.6pt; color: #333; line-height: 1.55; }
.grid { display: grid; grid-template-columns: 1fr 58mm; gap: 8mm; margin-top: 5.5mm; }
h2 { font-size: 8pt; text-transform: uppercase; letter-spacing: 1.2px; color: #6a6a6a; margin: 0 0 2mm; }
section { margin-bottom: 4.5mm; }
ul { margin: 0; padding-left: 4mm; }
li { margin-bottom: 1.1mm; }
.job { margin-bottom: 3.2mm; }
.job-top { display: flex; justify-content: space-between; font-weight: 700; }
.job-top span:last-child { font-weight: 400; color: #555; font-size: 8.6pt; white-space: nowrap; }
.role { color: #444; font-style: italic; margin-bottom: .8mm; }
.skill b { display: block; font-size: 9pt; }
.skill { margin-bottom: 2.2mm; color: #333; }
.small { font-size: 8.6pt; color: #333; }
footer { font-size: 7.6pt; color: #888; margin-top: 2mm; }
"""

def esc(s):
    return html.escape(s)

def build(slug, r):
    jobs = "".join(
        f'<div class="job"><div class="job-top"><span>{esc(c)}</span><span>{esc(d)}</span></div>'
        f'<div class="role">{esc(t)}</div><ul>' + "".join(f"<li>{esc(b)}</li>" for b in bl) + "</ul></div>"
        for c, t, d, bl in r["experience"]
    )
    skills = "".join(f'<div class="skill"><b>{esc(a)}</b>{esc(b)}</div>' for a, b in r["skills"])
    edu = "".join(f'<div class="skill"><b>{esc(a)}</b>{esc(b)}</div>' for a, b in EDUCATION)
    creds = "".join(f"<li>{esc(c)}</li>" for c in CREDENTIALS)
    prof = "".join(f"<li>{esc(p)}</li>" for p in r["profile"])
    contact = "<br>".join(esc(c) for c in CONTACT)
    doc = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Daniel Ori – CV</title><style>{CSS}</style></head>
<body><div class="page">
<header><div><h1>Daniel Ori</h1><div class="headline">{esc(r['headline'])}</div><!-- tailored for: {esc(r['target'])} --></div>
<div class="contact">{contact}</div></header>
<div class="grid"><div>
<section><h2>Profile</h2><ul>{prof}</ul></section>
<section><h2>Experience</h2>{jobs}</section>
</div><aside>
<section><h2>Strengths</h2>{skills}</section>
<section><h2>Tools</h2><div class="small">{esc(r['tools'])}</div></section>
<section><h2>Education</h2>{edu}</section>
<section><h2>Credentials</h2><ul class="small">{creds}</ul></section>
<section><h2>Portfolio</h2><div class="small">danielori.website. Case studies: Figorr CCI Platform, AFaaS Payment Portal, Axxess Website, CTCare</div></section>
</aside></div>
</div></body></html>"""
    p = OUT / f"{slug}.html"
    p.write_text(doc, encoding="utf-8")
    return p

if __name__ == "__main__":
    pages = [str(build(s, r)) for s, r in ROLES.items()]
    js = """
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
  for (const f of JSON.parse(process.argv[1])) { const p = await b.newPage();
    await p.goto('file://' + f); await p.pdf({ path: f.replace(/\\.html$/, '.pdf'), format: 'A4', printBackground: true });
    const over = await p.evaluate(() => { const e = document.querySelector('.page'); return e.scrollHeight > e.clientHeight; });
    console.log(f, over ? 'OVERFLOWS PAGE' : 'fits one page'); await p.close(); }
  await b.close(); })();"""
    npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    subprocess.run(["node", "-e", js, json.dumps(pages)], check=True, env={**__import__("os").environ, "NODE_PATH": npm_root})
