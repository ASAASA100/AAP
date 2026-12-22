"""AAP website v1.0 page builder. Run: python build.py  -> writes HTML into ./public"""
from pathlib import Path
OUT = Path(__file__).parent / "public"
VER = "v1.14"
DOMAIN = "https://www.ascendingaipartners.com"
NAV = [("index.html", "Home"), ("responsible-ai.html", "Responsible AI"),
       ("workflow-reengineering.html", "Workflow reengineering"), ("ai-native.html", "Becoming AI-native")]

def head(title, desc, path, ld=""):
    return f"""<!doctype html>
<html lang="en-IE"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' https://enkwzrurcvqhzsplvvnt.supabase.co; form-action https://formsubmit.co; base-uri 'self'; object-src 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin"><meta name="author" content="Ascending AI Partners">
<meta name="msvalidate.01" content="D333A122BC602F36B5E716D7D33C9959">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{'' if path=='index.html' else path}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{DOMAIN}/{'' if path=='index.html' else path}"><meta property="og:image" content="{DOMAIN}/assets/og-image.jpg"><meta property="og:locale" content="en_IE">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0a0f3c"><meta name="generator" content="AAP site {VER}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=1.14">{ld}</head><body>
<a class="skip" href="#main">Skip to content</a>"""


import json
ORG = {"@type": ["Organization", "ProfessionalService"], "@id": DOMAIN + "/#org", "name": "Ascending AI Partners", "alternateName": "AAP",
  "url": DOMAIN + "/", "logo": DOMAIN + "/assets/aap-mark.webp", "image": DOMAIN + "/assets/og-image.jpg", "email": "info@ascendingaipartners.com",
  "description": "Responsible and trustworthy AI governance, workflow reengineering and AI-native operating model advisory.",
  "address": {"@type": "PostalAddress", "addressLocality": "Dublin", "addressCountry": "IE"},
  "areaServed": [{"@type": "Country", "name": "Ireland"}, {"@type": "Country", "name": "United Kingdom"}, {"@type": "Place", "name": "Europe"}],
  "knowsAbout": ["Responsible AI", "AI governance", "Trustworthy AI", "EU AI Act readiness", "NIST AI RMF", "ISO/IEC 42001", "Workflow reengineering", "AI-native operating models", "AI literacy", "Programme governance"],
  "slogan": "Trustworthy AI, built into the work.",
  "sameAs": ["https://www.linkedin.com/company/145444865/"],
  "hasCredential": ["ISACA CGEIT", "PMI CPMAI+", "TOGAF 9.2", "PRINCE2 Practitioner", "ITIL 4 Foundation", "Lean Six Sigma Green Belt"]}
def jsonld(path, title, desc, extra):
    url = DOMAIN + "/" + ("" if path == "index.html" else path)
    graph = [ORG, {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": "en-IE", "isPartOf": {"@id": DOMAIN + "/#site"}, "about": {"@id": DOMAIN + "/#org"}}]
    if path == "index.html":
        graph.append({"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": "Ascending AI Partners", "publisher": {"@id": DOMAIN + "/#org"}, "inLanguage": "en-IE"})
    elif path != "404.html":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}, {"@type": "ListItem", "position": 2, "name": title.split(" · ")[0], "item": url}]})
    graph += extra or []
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/") + "</script>"
def service(name, desc, path):
    return {"@type": "Service", "name": name, "description": desc, "url": DOMAIN + "/" + path, "provider": {"@id": DOMAIN + "/#org"}, "areaServed": "Europe", "serviceType": name}
def faq(pairs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
def faq_html(pairs):
    return "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in pairs)

BRAND = '<img src="/assets/aap-mark.webp" alt="" width="40" height="42"><span class="bar" aria-hidden="true"></span><div><b>AAP</b><span>Ascending AI Partners</span></div>'

def header(path):
    links = "".join(f'<a href="/{"" if p=="index.html" else p}"{" aria-current=page" if p==path else ""}>{n}</a>' for p, n in NAV)
    return f"""<header class="site-header"><div class="wrap nav"><a class="brand" href="/" aria-label="AAP, Ascending AI Partners, home">{BRAND}</a>
<button class="menu-toggle" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Main">{links}<a class="btn btn-primary" href="/contact.html"{" aria-current=page" if path=="contact.html" else ""}>Book a Meeting</a></nav></div></header>"""

FOOTER = f"""<footer><div class="wrap"><div class="foot">
<div><a class="brand" href="/">{BRAND}</a><p style="margin-top:18px;max-width:340px">Responsible AI governance and workflow reengineering for organisations becoming AI-native. Based in Dublin, working across Ireland, the UK and Europe.</p></div>
<div><h4>Services</h4><a href="/responsible-ai.html">Responsible &amp; Trustworthy AI</a><a href="/responsible-ai.html#accountable">Accountable AI</a><a href="/workflow-reengineering.html">Workflow reengineering</a><a href="/ai-native.html">Becoming AI-native</a></div>
<div><h4>Company</h4><a href="/#about">About</a><a href="/our-ai.html">How we govern our own AI</a><a href="/#approach">How we work</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a></div>
<div><h4>Contact</h4><a data-email></a><a href="https://www.linkedin.com/company/145444865/" target="_blank" rel="noopener">LinkedIn</a><a href="/contact.html">Book a Meeting</a></div></div>
<div class="foot-base"><span>© <span data-year>2026</span> Ascending AI Partners (AAP). All rights reserved.</span><span>Site {VER} · No cookies. Anonymous usage counts only.</span></div></div></footer>"""

DIALOG = """<dialog id="offer-dialog" aria-labelledby="offer-title"><div class="dialog-top"><div><div class="eyebrow">AAP · Practical starter</div><h2 id="offer-title"></h2></div><button id="offer-close" class="dialog-close" type="button" aria-label="Close">✕</button></div><div id="offer-body"></div></dialog>"""

def page(path, title, desc, body, starters=False, ld=None):
    html = head(title, desc, path, jsonld(path, title, desc, ld)) + header(path) + f'<main id="main">{body}</main>' + FOOTER
    if starters: html += DIALOG
    html += '<script src="/assets/site.js?v=1.14" defer></script>'
    if starters: html += '<script src="/assets/starters.js?v=1.14" defer></script>'
    html += "</body></html>\n"
    (OUT / path).write_text(html, encoding="utf-8")

CTA = """<section class="tight"><div class="wrap"><div class="cta reveal"><div><div class="eyebrow" style="color:var(--cyan)">Start with one conversation</div><h2 style="color:#fff">Which AI decision or workflow needs a safer, faster path?</h2><p>A free 45-minute conversation: your priorities, your current AI use, and the one workflow where governance and redesign would pay back first. No obligation.</p></div>
<div class="actions" style="margin:0"><a class="btn btn-cyan" href="/contact.html">Book a Meeting</a><a class="btn btn-ghost" style="color:#fff;border-color:#5a68a8" data-booking hidden>Book a call directly</a><a class="btn btn-ghost" style="color:#fff;border-color:#5a68a8" data-email>Email us</a></div></div></div></section>"""

HOME_FAQ = [("What does Ascending AI Partners do?", "Ascending AI Partners (AAP) is a Dublin-based advisory firm that helps organisations adopt AI responsibly. We design AI governance and accountability, redesign workflows so AI improves measurable outcomes, and guide organisations on the journey to an AI-native operating model."),
 ("Who is AAP for?", "Leadership teams and business-unit heads in regulated and complex organisations, including financial services, insurance, telecommunications and retail, who need AI to deliver value they can defend to a board or regulator."),
 ("What is responsible and trustworthy AI governance?", "It is the set of owners, policies, controls, evaluations and monitoring that make AI use visible and accountable. AAP builds it on recognised frameworks such as the NIST AI Risk Management Framework, ISO/IEC 42001 and COBIT 2019."),
 ("What does becoming AI-native mean?", "An AI-native organisation designs its workflows, roles, data and governance around what AI can do, and improves them continuously. AAP describes the path in five stages: Explore, Assist, Augment, Automate and AI-native."),
 ("How does an engagement start?", "With a free 45-minute conversation. Most clients then take the AI Exposure Scan: two weeks, one business unit, fixed fee of €4,995 excluding VAT, delivering an AI inventory, risk register, board scorecard and workflow shortlist. A 90-day proof of value on one workflow follows, ending in a go/no-go decision backed by evidence."),
 ("What does the AI Exposure Scan cost?", "The AI Exposure Scan is a fixed fee of €4,995 excluding VAT for one business unit over two weeks.")]
RAI_FAQ = [("Do we need AI governance if we only use off-the-shelf AI tools?", "Yes. Most AI risk comes from how tools are used: the data people put in, the decisions outputs influence, and whether anyone checks the results. Governance covers use, not just models you build."),
 ("Will AI governance slow our teams down?", "Designed well, it does the opposite. Clear rules, owners and release criteria remove the uncertainty that stalls approvals. Controls are sized to the risk of each use case."),
 ("Can AAP tell us whether we comply with the EU AI Act?", "AAP assesses readiness and builds the governance, evidence and controls that compliance relies on. Legal classification and compliance determinations should be confirmed with your legal advisers; AAP works alongside them."),
 ("How long does a first AI governance engagement take?", "The AI Exposure Scan takes two weeks for one business unit at a fixed fee of €4,995 excluding VAT. Wider scopes typically take up to four weeks, depending on access to stakeholders.")]
# ---------------- HOME ----------------
home = """
<section class="hero"><div class="wrap hero-grid"><div>
<div class="eyebrow" style="color:var(--cyan)">Responsible AI · Workflow reengineering · AI-native operating models</div>
<h1>Know what AI is running in your business.<br><em>Who owns it. What it returns.</em></h1>
<p class="lead">If your board or regulator asked tomorrow, could you show them? We make AI use visible and owned, then redesign the work around it, so scattered pilots become measurable, defensible business outcomes.</p>
<div class="actions"><a class="btn btn-cyan" href="/contact.html">Book a Meeting</a><a class="btn btn-ghost" href="#scan">See the two-week Exposure Scan ↓</a></div>
<p class="hero-sub">Governance that speeds delivery up · Workflows fixed before they are automated · Value measured, not assumed</p></div>
<div class="panel" aria-label="The AAP path to AI-native"><div class="panel-top"><span>THE PATH TO AI-NATIVE</span><span><i class="dot"></i>AAP METHOD</span></div>
<h3>Govern. Redesign. Scale.</h3>
<div class="pline"><span class="n">01</span><div><b>Make AI risk visible and owned</b><small>Inventory, controls, named accountability</small></div><span class="pill">Govern</span></div>
<div class="pline"><span class="n">02</span><div><b>Redesign one high-value workflow</b><small>Assist, augment, automate, with human decisions kept explicit</small></div><span class="pill">Redesign</span></div>
<div class="pline"><span class="n">03</span><div><b>Prove it in 90 days, then scale</b><small>Baseline, evidence, go/no-go decision</small></div><span class="pill">Scale</span></div></div></div></section>

<div class="strip"><div class="wrap"><b>Frameworks we work with</b><span>NIST AI RMF</span><span>ISO/IEC 42001</span><span>EU AI Act readiness</span><span>COBIT 2019</span><span>TOGAF</span><span>Lean Six Sigma</span></div></div>

<section><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Why it matters now</div><h2>AI adoption is outpacing the way most organisations govern and run work.</h2></div><p>The question is no longer whether to use AI. It is whether your organisation can show who owns it, what it is allowed to do, and what it is actually delivering.</p></div>
<div class="grid-3">
<div class="problem reveal"><h3>Pilots that never scale</h3><p>Promising experiments stall because no one redesigned the workflow, set a baseline or agreed what success means.</p></div>
<div class="problem reveal"><h3>Risk that nobody owns</h3><p>AI use spreads faster than the inventory, the controls and the named owners needed to defend it to a board or regulator.</p></div>
<div class="problem reveal"><h3>Automating broken work</h3><p>Putting AI on top of a fragmented process makes the mess faster. The workflow has to be fixed first.</p></div></div></div></section>

<section id="scan" class="white"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Start here</div><h2>The AI Exposure Scan. Two weeks. Fixed fee.</h2></div><p>One business unit, examined with the people who run it. You finish with a clear view of what AI is in use, where the risk sits, who owns it and where the value is.</p></div>
<div class="scan reveal"><div class="scan-price"><div class="eyebrow" style="color:var(--cyan)">AI Exposure Scan</div><strong>€4,995</strong><p>Fixed fee, excluding VAT · two weeks · one business unit</p><a class="btn btn-cyan" href="/contact.html">Book the Exposure Scan</a></div>
<div><h3>What you leave with</h3><ul><li><b>AI inventory:</b> every AI use in the unit, with purpose, data and owner</li><li><b>Risk register:</b> risks classified, with control gaps and named owners</li><li><b>Board scorecard:</b> exposure, ownership and value on one page</li><li><b>Workflow shortlist:</b> up to three workflows where redesign would pay back first</li></ul></div></div>
<h3 class="reveal" style="margin:48px 0 20px">One scan. Three readers.</h3>
<div class="grid-3">
<div class="card reveal"><div class="num">BOARD &amp; CEO</div><h3>A defensible answer</h3><p>The board scorecard shows what AI is running, who is accountable and what it returns, in a form you can put in front of directors.</p></div>
<div class="card reveal"><div class="num">RISK &amp; COMPLIANCE</div><h3>Visibility and ownership</h3><p>The inventory and risk register show where AI touches data and decisions, which controls are missing and who owns each gap.</p></div>
<div class="card reveal"><div class="num">OPERATIONS &amp; FINANCE</div><h3>Where the value is</h3><p>The workflow shortlist names the work worth redesigning first, with a baseline and a value hypothesis to test.</p></div></div>
<h3 class="reveal" style="margin:48px 0 20px">How engagements build</h3>
<div class="steps">
<div class="step reveal"><div class="wk">45 minutes · no charge</div><h3>Introductory conversation</h3><p>Your priorities, your current AI use and whether a scan is the right first step.</p></div>
<div class="step reveal"><div class="wk">2 weeks · €4,995</div><h3>AI Exposure Scan</h3><p>Inventory, risk register, board scorecard and workflow shortlist for one business unit.</p></div>
<div class="step reveal"><div class="wk">90 days · scoped after the scan</div><h3>Proof of value</h3><p>One workflow redesigned and proven against a baseline, ending in a go/no-go decision.</p></div>
<div class="step reveal"><div class="wk">Ongoing · by agreement</div><h3>Scale</h3><p>Governance, operating model and capability built out across further units.</p></div></div></div></section>

<section id="services"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">What we do</div><h2>Three services. One path to AI-native.</h2></div><p>Each service stands on its own. Together they give you the foundations, the redesigned work and the capability to keep improving.</p></div>
<div class="grid-3">
<article class="card offer-card reveal"><div class="num">01 · GOVERN</div><h3>Responsible &amp; Trustworthy AI</h3><p>Make AI risk visible, owned and manageable, with the evidence leadership needs for informed adoption and regulatory readiness.</p><ul><li>AI inventory and risk register</li><li>Policy, controls and release criteria</li><li>Accountability charter with named owners</li><li>EU AI Act readiness review with your advisers</li></ul><a class="more" href="/responsible-ai.html">Explore governance →</a></article>
<article class="card offer-card reveal"><div class="num">02 · REDESIGN</div><h3>Workflow reengineering</h3><p>Redesign one important workflow with the people who own it, then prove AI's contribution against a measured baseline.</p><ul><li>Work, effort and exception mapping</li><li>Assist, augment and automate by design</li><li>Working demonstrator and evidence</li><li>90-day proof of value with go/no-go</li></ul><a class="more" href="/workflow-reengineering.html">Explore reengineering →</a></article>
<article class="card offer-card reveal"><div class="num">03 · SCALE</div><h3>Becoming AI-native</h3><p>Move from isolated use to an operating model where AI, people, data and governance are designed together.</p><ul><li>AI-native maturity assessment</li><li>Operating model and portfolio governance</li><li>Leadership and business-unit AI literacy</li><li>Benefits tracking and continuous improvement</li></ul><a class="more" href="/ai-native.html">Explore the journey →</a></article>
</div></div></section>

<section class="dark"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">The AI-native journey</div><h2 style="color:#fff">Five stages, from experiments to an AI-native operating model.</h2></div><p>Most organisations sit across several stages at once. Select a stage to see the typical risk, the next move and the evidence that shows progress.</p></div>
<div id="journey" class="journey" role="tablist" aria-label="AI-native journey stages"></div><div id="stage-detail" class="stage-detail" role="tabpanel" aria-live="polite"></div></div></section>

<section id="approach"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">How we work</div><h2>A 90-day proof of value. One workflow. A measurable decision.</h2></div><p>We start with a business priority and the people who own it, establish the baseline, prove the redesigned work, and expand only when the evidence supports it.</p></div>
<div class="steps">
<div class="step reveal"><div class="wk">Weeks 1–2</div><h3>Baseline</h3><p>Map the work, volumes, handoffs and current AI use. Agree the measures and the risk boundary.</p></div>
<div class="step reveal"><div class="wk">Weeks 3–6</div><h3>Design</h3><p>Redesign the workflow and define human and AI responsibilities, controls and owners.</p></div>
<div class="step reveal"><div class="wk">Weeks 7–10</div><h3>Prove</h3><p>Test against representative work. Capture quality, effort, exceptions and adoption evidence.</p></div>
<div class="step reveal"><div class="wk">Weeks 11–13</div><h3>Decide &amp; scale</h3><p>A go/no-go decision backed by evidence, with an operating playbook and scale plan.</p></div></div></div></section>

<section class="white"><div class="wrap layers"><div class="reveal"><div class="eyebrow">Inside an AI operating system</div><h2>The model is the base, not the business.</h2><p class="lead">Foundation models provide language and reasoning. The layers built around them connect that capability to your context, data and ways of working, with governance running through every layer.</p>
<div id="layer-info" class="layer-info" role="status"></div>
<div class="guard"><span>Permissions</span><span>Evidence</span><span>Human decisions</span><span>Evaluation</span><span>Monitoring</span></div></div>
<div id="stack" class="stack reveal" aria-label="Five layers above a foundation model"></div></div></section>

<section class="soft"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Selected engagements</div><h2>Delivered in regulated, complex environments.</h2></div><p>Anonymised to respect client confidentiality. Detailed references are available on request.</p></div>
<div class="grid-3">
<div class="case reveal"><span class="tag">Asset management · Legora AI</span><h3>Enterprise AI rollout across six business functions</h3><div class="proof"><span><b>6</b>functions live</span><span><b>€0.5m</b>initial savings identified &amp; tracked</span><span><b>2</b>platforms: Legora AI, Microsoft Copilot</span></div><dl><dt>Focus</dt><dd>Senior member of the firm's Enterprise AI Working Group, leading the rollout of Legora AI as the primary platform, supported by Microsoft Copilot, across operations, client reporting, audit, risk, compliance and legal.</dd><dt>What changed</dt><dd>AI use cases agreed with each head of function, then implemented and managed, with €0.5m in initial savings identified and tracked across all teams, alongside productivity gains. The work also introduced new ways of thinking about end-to-end processes across business units, improving speed to market.</dd></dl><a class="more" href="/our-ai.html#finance-brain">How we extend this to Finance →</a></div>
<div class="case reveal"><span class="tag">Financial services · Pillar bank</span><h3>Governance and delivery for a regulated transformation</h3><dl><dt>Focus</dt><dd>Programme governance, decision ownership and delivery assurance in a heavily regulated environment.</dd><dt>What changed</dt><dd>Clearer accountability, faster decision cycles and stronger evidence for oversight.</dd></dl></div>
<div class="case reveal"><span class="tag">Telecommunications</span><h3>Digital transformation across operations and customer journeys</h3><dl><dt>Focus</dt><dd>Workflow redesign, programme leadership and change adoption across multiple business units.</dd><dt>What changed</dt><dd>Reduced handoffs, better visibility of delivery and benefits tracked against baseline.</dd></dl></div></div></div></section>

<section id="about"><div class="wrap founder"><div class="reveal"><div class="eyebrow">About AAP</div><h2>Led by practitioners who have run the programmes, not just advised on them.</h2>
<p class="lead">Ascending AI Partners is led by a team with <b>150+ combined years of experience</b>: a CAIO (Chief AI Officer), Programme Director, AI Governance lead and Strategist, with experience across Insurance, Banking, Capital Markets, Retail, Telecommunications &amp; Media and Intelligent Enterprise Transformation.</p>
<div class="chips" aria-label="Selected team credentials"><span>ISACA CGEIT</span><span>PMI CPMAI+</span><span>TOGAF 9.2</span><span>CXO Transform AI Governance &amp; Ethics Leader</span><span>AI ROI Black Belt</span><span>PRINCE2 Practitioner</span><span>ITIL 4</span><span>Lean Six Sigma Green Belt</span></div><p style="margin-top:22px"><a class="more" href="/our-ai.html">See how we govern our own AI →</a></p></div>
<div class="reveal"><div class="principle"><b>Measure it or it did not happen.</b><p>Every engagement starts with a baseline and ends with evidence.</p></div><div class="principle"><b>Shorten the path to value.</b><p>One workflow, ninety days, a decision. Then scale what works.</p></div><div class="principle"><b>Build governance in, don't bolt it on.</b><p>Controls designed into the workflow speed delivery up rather than slowing it down.</p></div></div></div></section>
<section class="white"><div class="wrap"><div class="eyebrow">In brief</div><h2 style="margin-bottom:28px">Questions about AAP</h2>""" + faq_html(HOME_FAQ) + """</div></section>
""" + CTA

# ---------------- RESPONSIBLE AI ----------------
rai = """
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Responsible AI</div><div class="eyebrow" style="color:var(--cyan)">Service 01 · Govern</div>
<h1>Responsible &amp; Trustworthy AI</h1><p class="lead">Make AI risk visible, owned and manageable, so your organisation can adopt AI with confidence and show its regulators, board and customers how it is controlled.</p>
<div class="actions"><a class="btn btn-cyan" href="/contact.html">Book a governance conversation</a><button class="btn btn-ghost" data-offer="responsible">Try the programme starter</button></div></div></section>

<section><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Outcomes</div><h2>Governance that speeds delivery up.</h2></div><p>Good governance removes uncertainty. Teams know what is allowed, who decides, and what evidence they need, so approved use cases move faster.</p></div>
<div class="grid-4">
<div class="card reveal"><div class="icon">◎</div><h3>Visibility</h3><p>A complete inventory of AI use, data and vendors, with risk classified.</p></div>
<div class="card reveal"><div class="icon">⚖</div><h3>Control</h3><p>Proportionate controls and release criteria applied consistently.</p></div>
<div class="card reveal"><div class="icon">✓</div><h3>Assurance</h3><p>Evidence ready for the board, auditors and regulators.</p></div>
<div class="card reveal"><div class="icon">↗</div><h3>Faster adoption</h3><p>A clear path from idea to approved, monitored use.</p></div></div></div></section>

<section class="white"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">The programme</div><h2>Discover. Design. Prove. Operate.</h2></div><p>Built on recognised frameworks, including the NIST AI Risk Management Framework, ISO/IEC 42001 and COBIT 2019, and tailored to your size, sector and risk appetite.</p></div>
<div class="steps">
<div class="step reveal"><div class="wk">01 · Discover</div><h3>Know what you have</h3><p>AI inventory, stakeholder map, use-case intake and data flows.</p></div>
<div class="step reveal"><div class="wk">02 · Design</div><h3>Decide how it is controlled</h3><p>Risk and control register, policy, evaluation standards, and a legal applicability review with your advisers.</p></div>
<div class="step reveal"><div class="wk">03 · Prove</div><h3>Test one workflow</h3><p>Evaluate accuracy, misuse, bias where relevant, security and failure paths. Agree release criteria.</p></div>
<div class="step reveal"><div class="wk">04 · Operate</div><h3>Keep it under control</h3><p>Monitoring, incident response and a leadership risk scorecard.</p></div></div>
<p class="legal reveal" style="margin-top:22px"><b>Measures:</b> inventory coverage · overdue controls · evaluation completion · incident resolution time · workflow quality and time.</p></div></section>

<section id="accountable"><div class="wrap layers"><div class="reveal"><div class="eyebrow">Accountable AI</div><h2>Every AI system needs a named human owner.</h2><p class="lead">We make clear who owns the outcome, who can authorise action, what the AI may do on its own, and who responds when it falls short.</p>
<div class="actions"><button class="btn btn-primary" data-offer="accountable">Draft an accountability charter</button></div></div>
<div class="card reveal"><h3>The accountability charter</h3><ul><li><b>Owners:</b> business outcome, system, data, approver and escalation</li><li><b>Authority:</b> draft only, recommend, or execute bounded rules</li><li><b>Stop conditions:</b> when the AI must halt and escalate</li><li><b>Evidence:</b> sources, versions, decisions and approvals logged</li><li><b>Review:</b> outcome and guardrail scorecards on a set cadence</li></ul><p class="legal">Starting engagement: an accountability design workshop for one workflow.</p></div></div></section>

<section class="white"><div class="wrap"><div class="scan reveal"><div class="scan-price"><div class="eyebrow" style="color:var(--cyan)">Start here · AI Exposure Scan</div><strong>€4,995</strong><p>Fixed fee, excluding VAT · two weeks · one business unit</p><a class="btn btn-cyan" href="/contact.html">Book the Exposure Scan</a></div><div><h3>The first two weeks of governance</h3><p>AI inventory, risk register, board scorecard and a shortlist of workflows worth redesigning, for one business unit.</p><a class="more" href="/#scan">See what the scan covers →</a></div></div></div></section>

<section class="soft"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Deliverables</div><h2>What you leave with.</h2></div><p>Practical artefacts your teams use, not a report that sits on a shelf.</p></div>
<div class="grid-3">
<div class="card reveal"><h3>AI inventory &amp; risk register</h3><p>Every AI use classified by purpose, data, impact and owner.</p></div>
<div class="card reveal"><h3>Policy &amp; control framework</h3><p>Acceptable use, approval gates, evaluation standards and release criteria.</p></div>
<div class="card reveal"><h3>Board risk scorecard</h3><p>A concise view of AI exposure, control performance and value delivered.</p></div></div></div></section>

<section><div class="wrap"><div class="eyebrow">Questions leaders ask</div><h2 style="margin-bottom:28px">Frequently asked questions</h2>
""" + faq_html(RAI_FAQ) + """
<p class="legal" style="margin-top:22px">Starter tools on this page run entirely in your browser; nothing you type is sent. They support planning conversations and do not determine legal classification, certify compliance or replace legal advice.</p></div></section>
""" + CTA

# ---------------- WORKFLOW ----------------
wf = """
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Workflow reengineering</div><div class="eyebrow" style="color:var(--cyan)">Service 02 · Redesign</div>
<h1>Fix the workflow<br>before you automate it.</h1><p class="lead">We redesign important workflows with the people who own them, then use AI where it adds value: to assist, augment and automate. Human decisions stay explicit throughout.</p>
<div class="actions"><a class="btn btn-cyan" href="/contact.html">Scope a workflow</a><a class="btn btn-ghost" href="#calculator">Estimate the capacity ↓</a></div></div></section>

<section><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Three ways AI changes work</div><h2>Assist. Augment. Automate.</h2></div><p>Not every task should be automated. We match each part of the work to the right kind of help, and to the right level of human control.</p></div>
<div class="grid-3">
<div class="card reveal"><div class="num">ASSIST</div><h3>Prepare the work</h3><p>Gather evidence, draft documents and summarise history so people start from a strong first version.</p></div>
<div class="card reveal"><div class="num">AUGMENT</div><h3>Improve the decision</h3><p>Compare options, surface exceptions and explain trade-offs, while people apply judgement and decide.</p></div>
<div class="card reveal"><div class="num">AUTOMATE</div><h3>Run the bounded steps</h3><p>Execute repeatable rules with approvals, exception routes and a full record of what happened.</p></div></div></div></section>

<section class="white"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Where it applies</div><h2>Where could better work build a better business?</h2></div><p>Choose an outcome to see how the work could change, what people would receive and how improvement would be measured.</p></div>
<div class="tabs" id="outcome-tabs" role="group" aria-label="Business outcomes"></div><div class="flow" id="outcome-flow" aria-live="polite"></div></div></section>

<section><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">The approach</div><h2>One workflow. Ninety days. A measurable decision.</h2></div><p>You leave each phase with something concrete.</p></div>
<div class="grid-3">
<div class="card reveal"><div class="num">01</div><h3>Find the capacity</h3><ul><li>Map work, volumes, handoffs and exceptions</li><li>Baseline effort, quality and turnaround</li><li>Prioritise by value, feasibility and control</li></ul><p class="legal"><b>You leave with:</b> an opportunity map and a scoped first workflow.</p></div>
<div class="card reveal"><div class="num">02</div><h3>Prove a better way</h3><ul><li>Define human and AI responsibilities</li><li>Build a working demonstrator</li><li>Validate quality, exceptions and adoption</li></ul><p class="legal"><b>You leave with:</b> a tested design, evidence and a go/no-go decision.</p></div>
<div class="card reveal"><div class="num">03</div><h3>Make it stick</h3><ul><li>Integrate with agreed systems and controls</li><li>Train owners and operational teams</li><li>Track realised value and redeploy capacity</li></ul><p class="legal"><b>You leave with:</b> an operating playbook, benefits scorecard and scale plan.</p></div></div></div></section>

<section id="calculator" class="soft"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Make it tangible</div><h2>What could your team do with the time back?</h2></div><p>A simple capacity hypothesis to start the conversation. We then test it against observed work, implementation effort and review time.</p></div>
<div class="calc reveal"><div class="calc-fields">
<label>People doing this work<input id="people" type="number" min="0" max="100000" step="1" value="20"></label>
<label>Hours per person each week<input id="hours" type="number" min="0" max="80" step="0.5" value="5"></label>
<label>Assumed effort reduction (%)<input id="reduction" type="number" min="0" max="100" value="30"></label>
<label>Added team review hours / week<input id="review" type="number" min="0" max="100000" step="0.5" value="5"></label></div>
<div class="calc-out" aria-live="polite"><div class="eyebrow" style="color:var(--cyan)">Capacity estimate</div><strong id="capacity">25</strong><p style="font-size:16px;color:#fff;margin-top:10px">net team hours released each week</p><p id="formula"></p><p>Released capacity can go to analysis, customers and improvement.</p></div></div>
<p class="legal" style="margin-top:14px">Based on your assumptions, not an AAP forecast. Excludes build, training, transition and support effort.</p></div></section>
""" + CTA

# ---------------- AI NATIVE ----------------
an = """
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Becoming AI-native</div><div class="eyebrow" style="color:var(--cyan)">Service 03 · Scale</div>
<h1>From AI pilots to an<br>AI-native organisation.</h1><p class="lead">AI-native organisations design work, roles, data and governance around what AI can do, and keep improving. We help you get there step by step, with evidence at each stage.</p>
<div class="actions"><a class="btn btn-cyan" href="/contact.html">Assess your maturity</a><button class="btn btn-ghost" data-offer="education">Try the introduction module</button></div></div></section>

<section class="dark"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">The journey</div><h2 style="color:#fff">Where are you today, and what is the next move?</h2></div><p>Select a stage. Most organisations are at different stages in different business units, which is why we assess them unit by unit.</p></div>
<div id="journey" class="journey" role="tablist" aria-label="AI-native journey stages"></div><div id="stage-detail" class="stage-detail" role="tabpanel" aria-live="polite"></div></div></section>

<section><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">What changes</div><h2>Four shifts that define an AI-native organisation.</h2></div><p>Technology is the easy part. The shifts below are where the value is, and where most programmes stall.</p></div>
<div class="grid-4">
<div class="card reveal"><h3>Work</h3><p>Workflows redesigned around assist, augment and automate, not tasks bolted onto old processes.</p></div>
<div class="card reveal"><h3>People</h3><p>Roles, skills and judgement developed so teams use AI well and know when not to.</p></div>
<div class="card reveal"><h3>Data &amp; platforms</h3><p>Approved, permission-aware information connected to the work, with swappable models.</p></div>
<div class="card reveal"><h3>Governance</h3><p>Portfolio governance, accountability and benefits tracking run as an operating rhythm.</p></div></div></div></section>

<section class="white"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">How we help</div><h2>Assess. Plan. Build capability.</h2></div><p>Engagements are scoped to your starting point.</p></div>
<div class="grid-3">
<div class="card offer-card reveal"><h3>AI-native maturity assessment</h3><p>A unit-by-unit view of where you are across work, people, data and governance, with the highest-value next moves.</p></div>
<div class="card offer-card reveal"><h3>Operating model &amp; roadmap</h3><p>The target operating model, portfolio governance and a sequenced roadmap tied to measurable outcomes.</p></div>
<div class="card offer-card reveal"><h3>AI literacy &amp; enablement</h3><p>Leadership and business-unit sessions, scenario exercises and a team playbook. Practical judgement, not hype.</p><button class="btn btn-primary" data-offer="education" style="margin-top:auto">Try the 5-part introduction</button></div></div>
<p class="legal" style="margin-top:18px">The introduction module is self-study and runs in your browser. It is not accreditation, evidence of workplace competence or a compliance certificate.</p></div></section>
""" + CTA

# ---------------- CONTACT ----------------
contact = """
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Contact</div><div class="eyebrow" style="color:var(--cyan)">Contact</div>
<h1>Let's find your starting point.</h1><p class="lead">Tell us about the AI decision, risk or workflow on your mind. We'll reply within two working days to arrange a conversation.</p></div></section>
<section id="form"><div class="wrap contact-grid"><div>
<div class="contact-way"><div class="icon">✉</div><div><b>Email</b><br><a data-email></a></div></div>
<div class="contact-way" ><div class="icon">☎</div><div><b>Book a call</b><br><a data-booking hidden>Choose a time that suits you</a><span class="legal" style="display:block">A 45-minute conversation, by video.</span></div></div>
<div class="contact-way"><div class="icon">⌖</div><div><b>Location</b><br>Dublin, Ireland. Working across Ireland, the UK and Europe.</div></div>
<h3 style="margin-top:36px">What happens next</h3><ol style="color:var(--muted);padding-left:20px"><li>We review your note and reply within two working days.</li><li>A 45-minute conversation.</li><li>A short written summary of options and a suggested first step.</li></ol></div>
<form class="form" id="contact-form" method="POST" action="#">
<div class="notice" id="sent" hidden role="status"><b>Thank you.</b> Your message has been sent. We'll be in touch within two working days.</div>
<input type="hidden" name="_subject" value="New enquiry from ascendingaipartners.com"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="true"><input type="hidden" name="_next" value=""><input type="hidden" name="Interests" value="">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row"><label>Name<input name="name" required maxlength="120" autocomplete="name"></label><label>Work email<input name="email" type="email" required maxlength="160" autocomplete="email"></label></div>
<div class="row"><label>Organisation<input name="organisation" maxlength="160" autocomplete="organization"></label><label>Role<input name="role" maxlength="120" autocomplete="organization-title"></label></div>
<fieldset style="border:0;padding:0;margin:0"><legend style="font-size:14px;font-weight:500;margin-bottom:6px">I'm interested in</legend><div class="checks">
<label><input type="checkbox" name="interest" value="AI Exposure Scan">AI Exposure Scan</label><label><input type="checkbox" name="interest" value="Responsible & Trustworthy AI">Responsible AI</label><label><input type="checkbox" name="interest" value="Accountable AI">Accountable AI</label>
<label><input type="checkbox" name="interest" value="Workflow reengineering">Workflow reengineering</label><label><input type="checkbox" name="interest" value="Becoming AI-native">Becoming AI-native</label>
<label><input type="checkbox" name="interest" value="AI literacy & enablement">AI literacy</label><label><input type="checkbox" name="interest" value="Not sure yet">Not sure yet</label></div></fieldset>
<label>What would you like to discuss?<textarea name="message" required maxlength="3000" placeholder="For example: we have AI pilots in three teams but no inventory or owner, and the board has started asking questions."></textarea></label>
<label style="display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:13.5px"><input type="checkbox" required style="width:18px;height:18px;min-height:0;margin-top:3px;accent-color:var(--accent)">I agree that AAP may use these details to respond to my enquiry, as described in the <a href="/privacy.html">privacy notice</a>.</label>
<button class="btn btn-primary" type="submit" style="width:100%;margin-top:8px">Send enquiry</button>
<p class="legal" style="margin-top:12px">Please don't include confidential or personal data beyond what's needed to respond.</p></form></div></section>
"""

our = """
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Our own AI</div><div class="eyebrow" style="color:var(--cyan)">How we govern our own AI</div>
<h1>We run our own firm<br>on governed AI.</h1><p class="lead">Ascending AI Partners operates on an AI operating system we built and govern ourselves. It is the live testbed for the methods we bring to clients, and it lets a boutique firm work at scale without enterprise headcount.</p>
<div class="actions"><a class="btn btn-cyan" href="/contact.html">Book a Meeting</a><a class="btn btn-ghost" href="/#scan">See the Exposure Scan</a></div></div></section>

<section><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">The operating system</div><h2>One governed control plane, not a collection of chat windows.</h2></div><p>Strategy, software engineering and knowledge management run through four layers. Governance sits inside the system, so every task is routed, recorded and checked the same way.</p></div>
<div class="grid-4">
<div class="card reveal"><div class="num">01 · ORCHESTRATION</div><h3>The right model for each task</h3><p>A routing layer sends each task to the model best suited to it, across Claude, Gemini, NotebookLM and Codex, and into automated workflows. No single model is a dependency.</p></div>
<div class="card reveal"><div class="num">02 · MEMORY</div><h3>Knowledge that compounds</h3><p>A structured knowledge base captures insights from each piece of work and indexes them, so they can be reused across sessions instead of being rediscovered.</p></div>
<div class="card reveal"><div class="num">03 · GOVERNANCE</div><h3>Controls built in</h3><p>Secrets are supplied at run time from a secrets manager and never stored in plain text. Every build passes a pre-flight gate for framework alignment and a Definition of Good checklist before it is delivered.</p></div>
<div class="card reveal"><div class="num">04 · PRESENTATION</div><h3>Outputs leaders can use</h3><p>Work is delivered as single-file executive consoles that open offline, all built to one design system.</p></div></div></div></section>

<section class="white"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Case study · Ascending AI Partners</div><h2>What it has produced for our own business.</h2></div><p>We are our own first client. The same workflows we propose to clients built this firm.</p></div>
<div class="grid-2">
<div class="card reveal"><h3>Brand and web presence</h3><p>AAP's brand identity and this website, including its security, search and analytics foundations, were established through the operating system's workflows.</p></div>
<div class="card reveal"><h3>Frameworks turned into tools</h3><p>PMI CPMAI v7 and EU AI Act frameworks were turned into interactive assessment applications. Alongside them, the AI ROI Blueprint Library holds 81 master blueprints across nine business domains, each with a step-by-step workflow, plus a multi-year ROI calculator by industry.</p></div>
<div class="card reveal" id="finance-brain"><h3>Finance Team Brain (concept)</h3><p>Building on our Legora AI rollout experience, we designed how an agentic operating system extends from legal and compliance into Finance: order-to-cash, payables, receivables, treasury, FP&amp;A, reconciliation and regulatory reporting. It includes an accounts-payable workflow specification and a "Finance desktop of the future" interface concept.</p><p class="legal">An AAP design concept for client conversations, not a deployed client system.</p></div>
<div class="card reveal"><h3>Insight to publication</h3><p>A thought-leadership pipeline turns captured insights into LinkedIn content, so reusable intellectual property builds with every engagement.</p></div></div>
<p class="legal" style="margin-top:22px">These applications support planning conversations. They do not determine legal classification, certify compliance or replace legal advice.</p></div></section>

<section class="soft" id="ai-team"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">The AI team behind AAP</div><h2>Specialist AI agents, led by experienced people.</h2></div><p>Our consultants work with a bench of specialist AI agents, built on more than 30 governed skills. They prepare analysis, drafts and evidence; our people challenge it, decide and sign off. Every client deliverable has a named human owner.</p></div>
<div class="grid-4">
<div class="card reveal"><div class="num">CHIEF OF STAFF</div><h3>Coordination</h3><p>Turns email, calendar and meeting notes into a prioritised daily plan, decisions and actions.</p></div>
<div class="card reveal"><div class="num">GOVERNANCE &amp; ETHICS</div><h3>Responsible AI</h3><p>Maps work against the EU AI Act, NIST AI RMF, COBIT and GDPR, and drafts risk registers and controls.</p></div>
<div class="card reveal"><div class="num">TECHNOLOGY</div><h3>Architecture</h3><p>Enterprise and AI architecture: capability maps, build-or-buy options and target-state designs.</p></div>
<div class="card reveal"><div class="num">TRANSFORMATION</div><h3>Change &amp; PMO</h3><p>Operating model, change readiness, SteerCo packs, RAID logs and benefits tracking.</p></div>
<div class="card reveal"><div class="num">CYBERSECURITY</div><h3>Security</h3><p>Threat modelling, control reviews and third-party risk across ISO 27001, NIST CSF and DORA.</p></div>
<div class="card reveal"><div class="num">BUSINESS ANALYSIS</div><h3>Process &amp; requirements</h3><p>Process mapping, requirements and automation analysis using BABOK, Lean and Six Sigma.</p></div>
<div class="card reveal"><div class="num">ORCHESTRATOR</div><h3>Multi-domain advice</h3><p>Routes cross-cutting questions to two or three specialists and combines their views into one attributed answer.</p></div>
<div class="card reveal"><div class="num">QUALITY GATE</div><h3>Definition of Good</h3><p>Checks every deliverable against fixed acceptance criteria before a person reviews and releases it.</p></div></div>
<p class="legal" style="margin-top:20px">AI agents assist our consultants; they do not make client decisions. Client data is handled only in approved tools, under the engagement's agreed data rules.</p></div></section>

<section class="white" id="assurance"><div class="wrap"><div class="intro reveal"><div><div class="eyebrow">Assurance</div><h2>Controls we operate today. Standards we are working towards.</h2></div><p>Evidence you can check on this site, not a badge. Our own firm is the first test of the governance we recommend.</p></div>
<div class="grid-3">
<div class="card reveal"><div class="num">DATA</div><h3>Minimal by design</h3><p>No cookies and no visitor identifiers. Usage counts are anonymous and respect Do Not Track and Global Privacy Control. Enquiries go to a store that accepts new records but cannot be read from the public website.</p></div>
<div class="card reveal"><div class="num">ENGINEERING</div><h3>Hardened and scanned</h3><p>A strict content security policy, security headers set at the host, and automated secret scanning on every code change.</p></div>
<div class="card reveal"><div class="num">PEOPLE</div><h3>Human accountability</h3><p>AI agents prepare; named people review and release. Every client deliverable has a human owner and passes a fixed acceptance check first.</p></div></div>
<p class="legal" style="margin-top:20px"><b>Status:</b> AAP holds no ISO/IEC 27001, ISO/IEC 42001 or SOC 2 certification today. We are scoping alignment to ISO/IEC 27001 and ISO/IEC 42001, supported by GDPR and DORA third-party readiness evidence. We will state dates here once they are committed.</p></div></section>

<section><div class="wrap founder"><div class="reveal"><div class="eyebrow">Why it matters to you</div><h2>We ask clients for nothing we do not do ourselves.</h2><p class="lead">Routing, memory, controls and review gates are what we help clients put around their own AI. Ours run every day, on real commercial work.</p></div>
<div class="reveal"><div class="principle"><b>Governed by design.</b><p>Controls are part of how work moves, not a review added at the end.</p></div><div class="principle"><b>Model-independent.</b><p>Tasks are routed on merit, and any model can be replaced.</p></div><div class="principle"><b>Evidence before delivery.</b><p>Nothing ships without passing its quality gate.</p></div></div></div></section>
""" + CTA

privacy = """
<section class="page-hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Privacy</div><h1>Privacy notice</h1><p class="lead">How Ascending AI Partners handles information on this website. Last updated 10 December 2026.</p></div></section>
<section><div class="wrap" style="max-width:820px">
<h3>Who we are</h3><p>Ascending AI Partners ("AAP"), Dublin, Ireland. Contact: <a data-email></a>.</p>
<h3>What we collect</h3><p>Only what you choose to send through the contact form or by email: your name, work email, organisation, role and message. The website uses no cookies, no advertising trackers and no third-party analytics.</p>
<h3>Usage counts</h3><p>To understand which pages and tools are useful, the site records anonymous counts of page views and of clicks on our contact, booking, email and starter-tool buttons. Each count holds the page address, the referring website's domain and any campaign tag in the link. We store no cookie, no visitor or device identifier and no IP address with these counts, so they cannot be linked to you or to an enquiry you send. If your browser sends a Do Not Track or Global Privacy Control signal, nothing is counted.</p>
<h3>Why we use it</h3><p>To respond to your enquiry and, if you wish, to arrange and follow up a conversation. The lawful basis is our legitimate interest in responding to enquiries and, where relevant, steps taken at your request before entering into a contract.</p>
<h3>Who processes it</h3><p>Contact-form submissions and the anonymous usage counts are stored in our database (Supabase, hosted in the EU, Frankfurt). Submissions are also relayed to our inbox by a form-delivery service (FormSubmit). Meeting bookings are handled by Cal.com. Our website is hosted by Render and fonts are served by Google Fonts. These providers process limited technical data, such as IP addresses, to deliver their services.</p>
<h3>Starter tools</h3><p>The programme starter, accountability charter and introduction module run entirely in your browser. Nothing you type into them is sent to us or stored on a server.</p>
<h3>Retention</h3><p>We keep enquiry correspondence for up to 24 months unless it becomes part of an engagement, or you ask us to delete it sooner.</p>
<h3>Your rights</h3><p>Under the GDPR you can ask to access, correct or delete your data, object to or restrict its use, and lodge a complaint with the Data Protection Commission (dataprotection.ie). Email us to exercise these rights.</p>
</div></section>"""

notfound = """<section class="page-hero"><div class="wrap"><h1>Page not found</h1><p class="lead">The page you were looking for has moved or doesn't exist.</p><div class="actions"><a class="btn btn-cyan" href="/">Go to the home page</a></div></div></section>"""

D = "Responsible and trustworthy AI governance, workflow reengineering and the journey to becoming AI-native. Ascending AI Partners, Dublin."
SCAN_LD = dict(service("AI Exposure Scan", "Two-week fixed-fee assessment of one business unit: AI inventory, risk register, board scorecard and workflow shortlist.", "#scan"), offers={"@type": "Offer", "price": "4995", "priceCurrency": "EUR", "description": "Fixed fee excluding VAT, one business unit, two weeks"})
page("index.html", "Ascending AI Partners · Trustworthy AI, built into the work", D, home, ld=[faq(HOME_FAQ), SCAN_LD])
page("responsible-ai.html", "Responsible & Trustworthy AI governance · AAP", "AI inventory, risk and controls, accountability charters and EU AI Act readiness, designed to speed adoption up. Ascending AI Partners.", rai, starters=True, ld=[service("Responsible & Trustworthy AI governance", "AI inventory, risk and control design, accountability charters and EU AI Act readiness.", "responsible-ai.html"), faq(RAI_FAQ)])
page("workflow-reengineering.html", "Workflow reengineering with AI · AAP", "Redesign important workflows to assist, augment and automate, proven in a 90-day proof of value. Ascending AI Partners.", wf, ld=[service("Workflow reengineering with AI", "Redesign workflows to assist, augment and automate, proven in a 90-day proof of value.", "workflow-reengineering.html")])
page("ai-native.html", "Becoming AI-native · AAP", "The five-stage journey from AI pilots to an AI-native operating model: maturity assessment, roadmap and AI literacy. Ascending AI Partners.", an, starters=True, ld=[service("AI-native transformation", "AI-native maturity assessment, operating model, roadmap and AI literacy.", "ai-native.html")])
page("our-ai.html", "How we govern our own AI · AAP", "Ascending AI Partners runs on its own governed AI operating system: model routing, structured memory, built-in controls and quality gates.", our)
page("contact.html", "Contact · Book a Meeting · AAP", "Book a Meeting conversation with Ascending AI Partners about responsible AI, workflow reengineering or becoming AI-native.", contact)
page("privacy.html", "Privacy notice · AAP", "How Ascending AI Partners handles information on this website.", privacy)
page("404.html", "Page not found · AAP", D, notfound)

urls = ["", "llms.txt", "responsible-ai.html", "workflow-reengineering.html", "ai-native.html", "our-ai.html", "contact.html", "privacy.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{DOMAIN}/{u}</loc><lastmod>2026-12-10</lastmod></url>" for u in urls if not u.endswith(".txt")) + "</urlset>\n")
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
(OUT / "robots.txt").write_text("# AAP: public marketing site. Search and AI answer engines are welcome.\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {DOMAIN}/sitemap.xml\n")
(OUT / "llms.txt").write_text(f"""# Ascending AI Partners (AAP)

> Dublin-based advisory firm for responsible and trustworthy AI governance, workflow reengineering and the journey to an AI-native operating model. Led by a team with 150+ combined years of experience: a CAIO (Chief AI Officer), Programme Director, AI Governance lead and Strategist. Serves Ireland, the UK and Europe. Contact: info@ascendingaipartners.com

## Services
- [Responsible & Trustworthy AI]({DOMAIN}/responsible-ai.html): AI inventory, risk and control register, policy, evaluation, accountability charter, EU AI Act readiness (with your legal advisers). Frameworks: NIST AI RMF, ISO/IEC 42001, COBIT 2019.
- [Workflow reengineering]({DOMAIN}/workflow-reengineering.html): redesign one workflow to assist, augment and automate; 90-day proof of value (baseline, design, prove, decide).
- [Becoming AI-native]({DOMAIN}/ai-native.html): five-stage journey (Explore, Assist, Augment, Automate, AI-native); maturity assessment, operating model, AI literacy.

## Entry offer
- [AI Exposure Scan]({DOMAIN}/#scan): two weeks, one business unit, fixed fee of EUR 4,995 excluding VAT. Delivers an AI inventory, risk register, board scorecard and a shortlist of up to three workflows to redesign.

## How AAP runs
- [How we govern our own AI]({DOMAIN}/our-ai.html): AAP operates on its own governed multi-agent AI operating system (model routing, structured memory, run-time secrets, quality gates).

## Key facts
- Engagements start with a free 45-minute conversation, then the AI Exposure Scan, then a 90-day proof of value on one workflow.
- Principles: measure it or it did not happen; shorten the path to value; build governance in, do not bolt it on.
- AAP does not certify legal compliance; legal classification is confirmed with the client's legal advisers.

## Contact
- [Contact and booking]({DOMAIN}/contact.html)
- [LinkedIn](https://www.linkedin.com/company/145444865/)
""")
INDEXNOW_KEY = "f38b1f08344bdda4fc42ebdeb535a288"
(OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
(OUT / ".well-known").mkdir(exist_ok=True)
(OUT / ".well-known" / "security.txt").write_text("Contact: mailto:info@ascendingaipartners.com\nExpires: 2027-12-09T00:00:00.000Z\nPreferred-Languages: en\nCanonical: " + DOMAIN + "/.well-known/security.txt\n")
print("built", len(list(OUT.glob('*.html'))), "pages")
