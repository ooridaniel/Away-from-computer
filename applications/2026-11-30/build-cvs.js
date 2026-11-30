// Builds three role-tailored one-page A4 CVs (HTML + PDF) from Daniel Ori's
// current CV (danielori.website/resume) and portfolio case studies.
// Every claim below is taken from the existing CV or published case studies;
// nothing is invented. Run: node build-cvs.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const contact = {
  name: 'Daniel Ori',
  email: 'oridaniel97@gmail.com',
  phone: '+44 7466 844813',
  location: 'Liverpool, UK · Remote',
  site: 'danielori.website',
  linkedin: 'linkedin.com/in/daniel-ori-793020b0',
};

const education = [
  ['MA Immersive Media', 'Liverpool John Moores University · 2026 – 2027 (in progress)'],
  ['BSc Computer Science', 'Covenant University · 2016'],
];
const credentials = 'Product Design by Google (Udacity, 2023) · Foundations of UX Design (Coursera, 2022) · Figma for UI/UX (Udemy, 2022) · Webflow 101 & 21-Day Design Portfolio (Webflow, 2024)';

const roles = {
  gearset: {
    file: '01-Gearset-Product-Designer-CV-Daniel-Ori',
    title: 'Product Designer',
    headline: 'Product designer who makes complex, technical workflows simple for people with very different levels of expertise — research-led, close to engineering, comfortable beyond Figma.',
    profile: [
      '8+ years designing and shipping B2B and operational products (payments, internal tools, AI-assisted workflows, multi-portal SaaS) with product managers and engineers from first problem conversation to production.',
      'Computer Science graduate who works in HTML, CSS and JavaScript — builds coded prototypes and design-system components, not only static screens.',
      'Designs AI-assisted products at Babban Gona, with clear human control, review and recovery paths built into the core flow.',
    ],
    experience: [
      ['Babban Gona', 'Senior Product Designer', 'Jan 2025 – Present', 'Remote', [
        'AFaaS Payment Portal: mapped finance roles, payee types, validation rules and approval responsibilities across eight connected modules before designing single and batch payment flows, review states and audit trails.',
        'Rana Studio: designed a script-to-video AI workflow that lets users review, edit one scene and recover from partial generation failures without losing work — a reusable AI interaction model.',
        'Build reusable interface patterns and partner with product, engineering and domain teams from problem framing through delivery.',
      ]],
      ['Cavista (Axxess Global Partner)', 'Senior UI/UX Designer', 'Apr 2023 – Present', 'Remote', [
        'Led design of CTCare, a leave-management service spanning employees, managers, People Team and Finance; won Cavista\'s 2024 internal hackathon and moved into production development.',
        'Translate requirements into flows, prototypes and interface specifications that give engineering a clear path to delivery.',
      ]],
      ['Figorr', 'Lead Product Designer', '2023 – Ongoing', 'Remote', [
        'Designed a B2B/B2C cold-chain platform: three connected portals (customer, facility owner, admin), 500+ screens and states, plus the token and component system behind them.',
      ]],
      ['uLesson Group (for Miva University)', 'Web Designer', 'Jun 2023 – Mar 2024', '', [
        'Helped deliver Miva University\'s first official website before launch, in close partnership with engineering.',
      ]],
      ['FlexiSAF Edusoft', 'Product Designer', 'Aug 2019 – Dec 2022', '', [
        'Designed education products across web and mobile; used wireframes, prototypes and testing to refine ideas with developers and stakeholders.',
      ]],
      ['Rosabon Financial Services', 'UI/UX Designer', 'Jul 2017 – Aug 2019', '', [
        'Designed financial product experiences; created implementation documentation and contributed to early product strategy.',
      ]],
    ],
    skills: [
      ['Discovery & research', 'User interviews, usability testing, workflow and role mapping, A/B testing, using product data to prioritise'],
      ['Complex workflows', 'Multi-role journeys, edge cases and failure paths, data-dense B2B interfaces'],
      ['Build & prototype', 'Figma, coded prototypes (HTML/CSS/JS), design systems, Framer, Webflow'],
      ['AI in practice', 'Designing AI-assisted products with human review, uncertainty and recovery states'],
    ],
  },

  place: {
    file: '02-Place-UIUX-Designer-CV-Daniel-Ori',
    title: 'UI/UX Designer — first design hire',
    headline: 'Product designer ready to own design end-to-end as a team of one: UX strategy, a design system from scratch, and AI-driven features for complex B2B software.',
    profile: [
      '8+ years in complex B2B and operational software — payments, internal tools, multi-portal SaaS — often as the lead or sole designer reporting into product and engineering leadership.',
      'Built a token and component system from scratch to carry a 500+ screen, three-portal B2B platform through seven product phases.',
      'Designs genuine AI products: an AI script-to-video tool built on explicit human-control principles, plus AI-assisted internal products at Babban Gona.',
    ],
    experience: [
      ['Figorr', 'Lead Product Designer', '2023 – Ongoing', 'Remote', [
        'Owned design for a B2B/B2C cold-chain marketplace: three connected portals for customers, facility owners and operations, 500+ screens and states.',
        'Created the design system from scratch — tokens, components and patterns — and carried it from customer-zero concepts through a full admin redesign and two website cycles.',
      ]],
      ['Babban Gona', 'Senior Product Designer', 'Jan 2025 – Present', 'Remote', [
        'Rana Studio (AI product): mapped where AI generation creates uncertainty and designed review, partial-failure and scene-level recovery states — now a reusable AI interaction model.',
        'AFaaS Payment Portal: defined roles and risk-based approval flows across eight modules; designed single/batch payment, review and audit states with test plans.',
      ]],
      ['Cavista (Axxess Global Partner)', 'Senior UI/UX Designer', 'Apr 2023 – Present', 'Remote', [
        'Led design of CTCare, a leave service for employees, managers, People Team and Finance; won the 2024 internal hackathon and moved into production development.',
        'Redesigned the Axxess website to explain a complex care-at-home technology company quickly.',
      ]],
      ['uLesson Group · FlexiSAF Edusoft', 'Web Designer · Product Designer', 'Aug 2019 – Mar 2024', '', [
        'Delivered Miva University\'s first official website; designed education products across web and mobile using prototypes and testing.',
      ]],
      ['Rosabon Financial Services', 'UI/UX Designer', 'Jul 2017 – Aug 2019', '', [
        'Designed financial product experiences; created implementation documentation and contributed to product strategy.',
      ]],
    ],
    skills: [
      ['Strategy & research', 'UX strategy, personas and role definition, interviews, usability testing, journey mapping'],
      ['Design systems', 'Tokens, component libraries, documentation — built from scratch, solo'],
      ['AI features', 'Human-in-the-loop flows, uncertainty, partial-failure and recovery states'],
      ['Tools', 'Figma, FigJam, Miro, Framer, Webflow, HTML/CSS/JS'],
    ],
  },

  revolut: {
    file: '03-Revolut-Product-Designer-Platform-CV-Daniel-Ori',
    title: 'Product Designer (Platform)',
    headline: 'Product designer for internal platforms: payments operations, back-office tools and AI workflows — turning fragmented, rule-heavy processes into clear, scalable interfaces.',
    profile: [
      '8+ years designing in-house products, most recently internal tools for finance, operations and People teams, where one wrong decision costs somebody something real.',
      'Maps end-to-end behaviour first — roles, states, edge cases and failure paths — then builds scalable UI patterns for data-dense, multi-step workflows.',
      'BSc Computer Science; prototypes in HTML/CSS/JS and reasons comfortably about backend-driven logic with engineers and data teams.',
    ],
    experience: [
      ['Babban Gona', 'Senior Product Designer', 'Jan 2025 – Present', 'Remote', [
        'AFaaS Payment Portal (financial infrastructure): mapped payee types, validation rules and approval responsibilities across eight connected modules; designed single and batch payments, maker-checker review, risk visibility and audit states.',
        'Rana Studio (AI tooling): designed a script-to-video AI workflow with explicit human control, partial-failure handling and scene-level recovery.',
        'Build reusable interface patterns with product, engineering and domain teams from problem framing through delivery.',
      ]],
      ['Cavista (Axxess Global Partner)', 'Senior UI/UX Designer', 'Apr 2023 – Present', 'Remote', [
        'Led CTCare, an internal leave-management service across employees, managers, temporary approvers, People Team, Finance and admins — privacy, exceptions and accountability mapped end to end. Won the 2024 internal hackathon; moved into production development.',
      ]],
      ['Figorr', 'Lead Product Designer', '2023 – Ongoing', 'Remote', [
        'Designed an operations "control room" admin portal plus customer and owner portals aligning facilities, orders, payments, documents and telemetry — 500+ screens backed by a token and component system.',
      ]],
      ['uLesson Group · FlexiSAF Edusoft', 'Web Designer · Product Designer', 'Aug 2019 – Mar 2024', '', [
        'Delivered Miva University\'s first official website; designed education products across web and mobile.',
      ]],
      ['Rosabon Financial Services', 'UI/UX Designer', 'Jul 2017 – Aug 2019', '', [
        'Designed financial product experiences; created implementation documentation and contributed to product strategy.',
      ]],
    ],
    skills: [
      ['Systems thinking', 'Role and permission models, state mapping, edge cases, approval and audit flows'],
      ['Data-heavy UI', 'Tables, dashboards, bulk actions, complex states, typography and grids'],
      ['Scale', 'Design systems, reusable patterns, async documentation for distributed teams'],
      ['Technical', 'BSc Computer Science, HTML/CSS/JS prototyping, Figma, Framer'],
    ],
  },
};

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

function html(r) {
  const exp = r.experience.map(([co, role, dates, loc, bullets]) => `
    <div class="job"><div class="jh"><div><b>${esc(role)}</b> · ${esc(co)}${loc ? ` <span class="m">· ${loc}</span>` : ''}</div><div class="m">${dates}</div></div>
    <ul>${bullets.map((b) => `<li>${esc(b)}</li>`).join('')}</ul></div>`).join('');
  return `<!doctype html><html><head><meta charset="utf-8"><title>${contact.name} — ${esc(r.title)}</title>
<style>
@page{size:A4;margin:14mm 15mm}
*{box-sizing:border-box}body{font-family:Helvetica,Arial,sans-serif;color:#1a1a1a;font-size:9.6pt;line-height:1.38;margin:0}
h1{font-size:20pt;margin:0;letter-spacing:-.3px}.t{font-size:11pt;color:#444;margin-top:2px}
.top{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:1.5px solid #1a1a1a;padding-bottom:8px}
.c{text-align:right;font-size:8.8pt;color:#333;line-height:1.5}
.hl{font-size:10.4pt;margin:9px 0 4px}
h2{font-size:8.4pt;letter-spacing:1.2px;text-transform:uppercase;color:#666;margin:11px 0 4px;border-bottom:1px solid #ddd;padding-bottom:2px}
ul{margin:2px 0 0 0;padding-left:14px}li{margin:1px 0}
.job{margin-bottom:6px}.jh{display:flex;justify-content:space-between}.m{color:#666}
.sk{display:grid;grid-template-columns:30% 70%;row-gap:2px}.sk b{font-weight:600}
</style></head><body>
<div class="top"><div><h1>${contact.name}</h1><div class="t">${esc(r.title)}</div></div>
<div class="c">${contact.email}<br>${contact.phone}<br>${contact.location}<br>${contact.site} · ${contact.linkedin}</div></div>
<div class="hl">${esc(r.headline)}</div>
<h2>Profile</h2><ul>${r.profile.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>
<h2>Experience</h2>${exp}
<h2>Skills</h2><div class="sk">${r.skills.map(([k, v]) => `<b>${esc(k)}</b><span>${esc(v)}</span>`).join('')}</div>
<h2>Education</h2>${education.map(([d, w]) => `<div><b>${d}</b> · ${w}</div>`).join('')}
<div class="m" style="margin-top:3px">${esc(credentials)}</div>
<div class="m" style="margin-top:6px">Portfolio and case studies: ${contact.site}</div>
</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  for (const r of Object.values(roles)) {
    const h = path.join(__dirname, r.file + '.html');
    fs.writeFileSync(h, html(r));
    const page = await browser.newPage();
    await page.goto('file://' + h);
    await page.pdf({ path: path.join(__dirname, r.file + '.pdf'), format: 'A4', printBackground: true });
    const pages = await page.evaluate(() => Math.ceil(document.body.scrollHeight / (297 * 3.78 - 28 * 3.78)));
    console.log(r.file, 'approx pages:', pages);
    await page.close();
  }
  await browser.close();
})();
