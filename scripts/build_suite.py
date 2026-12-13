"""Builds suite.scsoftwarehq.com from scripts/suite_data.py (shared design: assets/sc.css + assets/sc.js; this site's look:
assets/site.css). Never hand-edit the generated pages.

    python scripts/build_suite.py
"""
import datetime
import html
import json
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suite_data import APPS, DOCS, GUIDES, MKT, SECURITY, SITE, SUPPORT, VALUES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
V = "1"
TODAY = datetime.date.today().isoformat()
FAMILY = [("home", "https://scsoftwarehq.com/", "SC Software"), ("apps", "https://apps.scsoftwarehq.com/", "Apps"),
          ("games", "https://games.scsoftwarehq.com/", "Games"), ("suite", SITE, "Jira apps")]
FAMILY_CSS = open(os.path.join(ROOT, "content", "family.css"), encoding="utf-8").read().strip()
BY_ID = {a["id"]: a for a in APPS}


def mkt(app, where, tab="overview"):
    """Marketplace listing link, tagged so trials can be traced back to the page that sent them."""
    return f"{MKT}{app['mkt']}?hosting=cloud&tab={tab}&utm_source=suite.scsoftwarehq.com&utm_medium=website&utm_campaign={quote(where)}"


def mail(to, subject, body=""):
    q = "subject=" + quote(subject) + ("&body=" + quote(body) if body else "")
    return f"mailto:{to}?{q}"


EVAL_BODY = ("Hi SC Software,\n\nWe are evaluating your Jira apps and would like an extended trial.\n\n"
             "Company:\nApps (SC Quality / DeliveryLens / ReleaseReady / AuditBinder):\nAtlassian site (yoursite.atlassian.net):\n"
             "Approximate number of users:\nHow long you need:\nAnything else (security questionnaire, procurement, tender deadline):\n\nThanks,\n")


def family_bar():
    links = []
    for key, url, label in FAMILY:
        cur = ' aria-current="page"' if key == "suite" else ""
        cls = ' class="sc-family__home"' if key == "home" else ""
        dot = '<span class="sc-family__dot" aria-hidden="true"></span>' if key == "home" else ""
        links.append(f'<a href="{url}"{cls}{cur}>{dot}{label}</a>')
    return f'<style id="sc-family-css">{FAMILY_CSS}</style>\n<nav class="sc-family" aria-label="SC Software sites"><div class="sc-family__in">{"".join(links)}</div></nav>'


NAV = [("Apps", "index.html#apps"), ("SC Quality", "sc-quality.html"), ("Free trial", "trial.html"), ("Security", "security.html"), ("Docs", DOCS)]


def shell(path, title, desc, body, body_class="", extra_head="", robots="index, follow", og_image="assets/img/suite-mark-512.png"):
    url = SITE + path
    def a(t, u):
        ext = ' target="_blank" rel="noopener"' if u.startswith("http") else ""
        return f'<a href="{u}"{ext}>{E(t)}</a>'
    nav = "".join(a(t, u) for t, u in NAV)
    apps = "".join(f'<li><a href="{x["page"]}">{E(x["name"])}</a></li>' for x in APPS)
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#07090f" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f6f8fc" media="(prefers-color-scheme: light)">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SC Engineering Suite">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/sc.css?v={V}">
<link rel="stylesheet" href="/assets/site.css?v={V}">
{extra_head}
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "d86223512b7c4da28629d92f74abe2d7"}}'></script>
</head>
<body class="ste {body_class}">
{family_bar()}
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="logo" href="/"><img src="/favicon.svg" alt="" width="32" height="32">SC Engineering Suite <small>for Jira</small></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <details class="menu"><summary>Menu <span aria-hidden="true">&#9776;</span></summary><nav class="menu-panel" aria-label="Main">{nav}<a href="compare.html">Compare</a><a href="guides.html">Guides</a></nav></details>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><a class="logo" href="/"><img src="/favicon.svg" alt="" width="32" height="32">SC Engineering Suite</a><p>Apps for Jira Cloud that run entirely on Atlassian. Made in the UK by SC Software, an Atlassian Marketplace Partner.</p></div>
      <div><h4>Apps</h4><ul>{apps}</ul></div>
      <div><h4>Buying</h4><ul><li><a href="trial.html">Free trial and evaluation</a></li><li><a href="security.html">Security and trust</a></li><li><a href="compare.html">Compare</a></li><li><a href="guides.html">Guides</a></li></ul></div>
      <div><h4>Help</h4><ul><li><a href="{DOCS}" target="_blank" rel="noopener">Documentation</a></li><li><a href="{mail(SUPPORT, 'SC Engineering Suite question')}">Email support</a></li><li><a href="{mail(SECURITY, 'Security report')}">Report a security issue</a></li><li><a href="https://scsoftwarehq.com/privacy/">Privacy</a></li></ul></div>
    </div>
    <p class="legal-line">&copy; 2026 SC Software, a trading name of Martin Wright, United Kingdom. Atlassian, Jira and Confluence are trademarks of Atlassian. SC Software is an Atlassian Marketplace Partner and is not otherwise affiliated with or endorsed by Atlassian.</p>
  </div>
</footer>
<script src="/assets/sc.js?v={V}"></script>
</body>
</html>
'''


def faq_html(faq):
    return '<div class="faq">' + "".join(f'<details><summary>{E(q)}</summary><div class="answer"><p>{E(a)}</p></div></details>' for q, a in faq) + "</div>"


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def ld(*items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(items)}, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG = {"@type": "Organization", "@id": "https://scsoftwarehq.com/#org", "name": "SC Software", "url": "https://scsoftwarehq.com/"}


def sw_ld(app):
    return {"@type": "SoftwareApplication", "name": f"{app['name']} for Jira", "applicationCategory": "BusinessApplication", "operatingSystem": "Jira Cloud (web)",
            "description": app["pitch"], "url": SITE + app["page"], "image": SITE + app["shot"], "publisher": {"@id": ORG["@id"]},
            "offers": {"@type": "Offer", "url": mkt(app, "schema"), "availability": "https://schema.org/InStock", "description": "30-day free trial on the Atlassian Marketplace"}}


def app_card(a, where):
    return f'''<a class="ste-card" style="--app: {a["rgb"]}" href="{a["page"]}">
  <span class="ste-card__top"><img src="{a["icon"]}" alt="" width="52" height="52"><span><b>{E(a["name"])}</b><small>{E(a["kicker"])}</small></span></span>
  <span class="ste-card__line">{E(a["tagline"])}</span>
  <span class="ste-card__go">See {E(a["name"])}</span>
</a>'''


def trial_band(where, app=None):
    if app:
        primary = f'<a class="btn btn--primary" href="{mkt(app, where)}" target="_blank" rel="noopener">Start a free trial on the Atlassian Marketplace</a>'
    else:
        primary = f'<a class="btn btn--primary" href="index.html#apps">Choose an app and start a free trial</a>'
    return f'''<section class="section"><div class="wrap"><div class="ste-band">
  <div><p class="eyebrow">Try before you buy</p><h2>30 days free. Longer for an evaluation.</h2>
  <p>Every app has a 30-day free trial on the Atlassian Marketplace with nothing switched off. Running a tender or a security review that needs longer? Ask us and we will approve an extended evaluation.</p></div>
  <div class="ste-band__ctas">{primary}<a class="btn btn--ghost" href="{mail(SUPPORT, 'Extended evaluation request', EVAL_BODY)}">Ask for an extended evaluation</a></div>
</div></div></section>'''


def page_home():
    cards = "".join(app_card(a, "home") for a in APPS)
    vals = "".join(f'<div class="value"><i aria-hidden="true">{i}</i><b>{E(t)}</b><p>{E(d)}</p></div>' for i, t, d in VALUES)
    q = BY_ID["sc-quality"]
    flow = "".join(f'<li style="--app: {a["rgb"]}"><a href="{a["page"]}"><img src="{a["icon"]}" alt="" width="40" height="40"><span><b>{E(a["name"])}</b>{E(s)}</span></a></li>'
                   for a, s in zip(APPS, ["Test every story and know when it is done", "See where work waits and what to change", "Decide go or no-go with a sealed record", "Hand auditors evidence, gaps first"]))
    faq = [("Do the apps work together?", "Yes, and each also works on its own. When SC Quality is installed, DeliveryLens, ReleaseReady and AuditBinder can show its testing summary as context or as an automatic check."),
           ("Where is our data stored?", "In your own Atlassian site. All four apps run on Atlassian Forge and make no calls outside Atlassian."),
           ("How do we buy?", "Through the Atlassian Marketplace, billed by Atlassian with the rest of your subscription. Every app has a 30-day free trial, and we can approve a longer evaluation."),
           ("Is there support?", "Yes, from the developer, by email, with a published service level agreement.")]
    body = f'''<section class="hero ste-hero"><div class="wrap hero-grid">
  <div><p class="eyebrow">Apps for Jira Cloud &middot; Run on Atlassian</p>
  <h1>Test it, ship it, <em>prove it</em>. All inside Jira.</h1>
  <p class="lead">Four apps for software teams: test management on the story, explainable flow metrics, go or no-go release decisions and audit evidence packs. No data leaves Atlassian.</p>
  <div class="hero-ctas"><a class="btn btn--primary" href="{mkt(q, 'home-hero')}" target="_blank" rel="noopener">Try SC Quality free</a><a class="btn btn--ghost" href="#apps">See all four apps</a></div>
  <ul class="trust"><li>30-day free trial</li><li>Runs on Atlassian Forge</li><li>Support from the maker</li></ul></div>
  <figure class="ste-shot" style="--app: {q["rgb"]}"><picture><source srcset="{q["shot_light"]}" media="(prefers-color-scheme: light)"><img src="{q["shot"]}" alt="{E(q["shot_alt"])}" width="1600" height="1000"></picture></figure>
</div></section>
<section class="section" id="apps"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">The suite</p><h2>Four apps. One workflow.</h2><p>Use one, or use them together. Each is sold separately on the Atlassian Marketplace.</p></div></div>
  <div class="ste-grid">{cards}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">How they fit</p><h2>From the first test to the audit</h2></div></div>
  <ol class="ste-flow">{flow}</ol>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Why teams choose them</p><h2>Built for Atlassian, built to be trusted</h2></div></div>
  <div class="values">{vals}</div>
</div></section>
{trial_band("home-band")}
<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Questions</p><h2>Good to know</h2></div></div>{faq_html(faq)}</div></section>'''
    head = ld(ORG, {"@type": "WebSite", "@id": SITE + "#site", "url": SITE, "name": "SC Engineering Suite", "publisher": {"@id": ORG["@id"]}}, faq_ld(faq),
              *[sw_ld(a) for a in APPS]) + '\n<meta name="msvalidate.01" content="373A2DD98340C6C5D9C2436596B910EB">'
    return shell("", "SC Engineering Suite: test management, flow, release and audit apps for Jira",
                 "Apps for Jira Cloud that run on Atlassian: SC Quality test management, SC DeliveryLens flow metrics, SC ReleaseReady go or no-go and SC AuditBinder evidence packs. 30-day free trial.",
                 body, "home", head)


def page_app(a):
    feats = "".join(f'<div class="p-feature"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in a["features"])
    gal = "".join(f'<figure><img src="{s}" alt="{E(c)}. Synthetic demo data." loading="lazy" width="1600" height="1000"><figcaption>{E(c)}</figcaption></figure>' for s, c in a["gallery"])
    who = "".join(f"<li>{E(w)}</li>" for w in a["who"])
    others = "".join(app_card(o, a["id"]) for o in APPS if o["id"] != a["id"])
    shot = (f'<picture><source srcset="{a["shot_light"]}" media="(prefers-color-scheme: light)"><img src="{a["shot"]}" alt="{E(a["shot_alt"])}" width="1600" height="1000"></picture>'
            if a.get("shot_light") else f'<img src="{a["shot"]}" alt="{E(a["shot_alt"])}" width="1600" height="1000">')
    vals = "".join(f'<div class="value"><i aria-hidden="true">{i}</i><b>{E(t)}</b><p>{E(d)}</p></div>' for i, t, d in VALUES)
    body = f'''<section class="hero ste-hero ste-hero--app" style="--app: {a["rgb"]}"><div class="wrap hero-grid">
  <div><p class="eyebrow ste-app-eyebrow"><img src="{a["icon"]}" alt="" width="28" height="28">{E(a["name"])} for Jira</p>
  <h1>{E(a["tagline"])}</h1>
  <p class="lead">{E(a["pitch"])}</p>
  <div class="hero-ctas"><a class="btn btn--primary" href="{mkt(a, a["id"] + '-hero')}" target="_blank" rel="noopener">Start a free trial</a><a class="btn btn--ghost" href="{a["docs"]}" target="_blank" rel="noopener">Read the docs</a></div>
  <ul class="trust"><li>30-day free trial</li><li>Runs on Atlassian</li><li>Billed through Atlassian</li></ul></div>
  <figure class="ste-shot">{shot}</figure>
</div></section>
<section class="section"><div class="wrap ste-problem"><p class="eyebrow">The problem</p><p class="ste-problem__text">{E(a["problem"])}</p></div></section>
<section class="section" style="--app: {a["rgb"]}"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">What it does</p><h2>Everything you need, nothing you have to maintain</h2></div></div>
  <div class="p-features">{feats}</div>
</div></section>
<section class="section"><div class="wrap"><div class="ste-gallery">{gal}</div></div></section>
<section class="section"><div class="wrap ste-who" style="--app: {a["rgb"]}"><div><p class="eyebrow">Who it is for</p><h2>Made for</h2><ul class="trust ste-who__list">{who}</ul></div>
  <div class="ste-who__cta"><a class="btn btn--primary" href="{mkt(a, a["id"] + '-who')}" target="_blank" rel="noopener">Try {E(a["name"])} free</a><a class="btn btn--ghost" href="{mkt(a, a["id"] + '-pricing', 'pricing')}" target="_blank" rel="noopener">See pricing on the Marketplace</a></div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Built for Atlassian</p><h2>Safe to install, easy to approve</h2><p><a href="security.html">Read how the apps handle data and security</a>.</p></div></div><div class="values">{vals}</div></div></section>
{trial_band(a["id"] + '-band', a)}
<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Questions</p><h2>{E(a["name"])} FAQ</h2></div></div>{faq_html(a["faq"])}</div></section>
<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">The rest of the suite</p><h2>Works well with</h2></div></div><div class="ste-grid ste-grid--3">{others}</div></div></section>'''
    head = ld(ORG, sw_ld(a), faq_ld(a["faq"]), {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "SC Engineering Suite", "item": SITE}, {"@type": "ListItem", "position": 2, "name": a["name"], "item": SITE + a["page"]}]})
    return shell(a["page"], f"{a['name']} for Jira: {a['kicker'].lower()} | SC Engineering Suite", a["pitch"][:155], body, "app", head, og_image=a["shot"])


def page_hero(eyebrow, h1, lead, extra=""):
    return f'<section class="page-hero"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'


def page_trial():
    steps = [("Pick an app", "Open its Atlassian Marketplace listing from this site."), ("Start the free trial", "A Jira site admin clicks Try it free and chooses your site. It takes a minute."),
             ("Use everything for 30 days", "Nothing is switched off during the trial, and anything you create stays yours."), ("Keep it, or don't", "Add a payment method in Atlassian to carry on. If you stop, your data stays readable and exportable.")]
    st = "".join(f'<li><b>{E(t)}</b><span>{E(d)}</span></li>' for t, d in steps)
    links = "".join(f'<a class="btn btn--ghost" href="{mkt(a, "trial-page")}" target="_blank" rel="noopener"><img src="{a["icon"]}" alt="" width="22" height="22"> {E(a["name"])}</a>' for a in APPS)
    faq = [("How long is the free trial?", "30 days, through the Atlassian Marketplace. A Jira site admin starts it from the app's listing or from Jira's app manager."),
           ("Can we have longer to evaluate?", "Yes. For tenders, security reviews and pilots we approve extended evaluations. Email us with your Atlassian site address and how long you need; we send written approval and Atlassian extends the trial on your site."),
           ("Is anything limited during the trial?", "No. Every feature works. If the trial ends without a subscription, everything you created stays readable and exportable; only editing and new data pause."),
           ("Can you fill in our security questionnaire?", "Yes. We complete vendor security questionnaires and can share our data processing agreement and service level agreement. See the security page for the basics."),
           ("How is billing handled?", "Atlassian bills you with the rest of your subscription, monthly or annually, so there is no new supplier to set up. Pricing is on each Marketplace listing."),
           ("Do you offer discounts?", "Atlassian's academic, community and open source discounts apply. For larger teams or a tender, ask us; we can issue a promotion code for your organisation.")]
    body = page_hero("Free trial and evaluation", "Try every app free. Evaluate properly.",
                     "Each app has a 30-day free trial on the Atlassian Marketplace with nothing held back. If your organisation needs longer, for a tender, a pilot or a security review, we will approve an extended evaluation.") + f'''
<section class="section"><div class="wrap"><ol class="ste-steps">{st}</ol><div class="ste-trial-links">{links}</div></div></section>
<section class="section"><div class="wrap"><div class="ste-band">
  <div><p class="eyebrow">Buying for a company</p><h2>Running a tender or a pilot?</h2>
  <p>Tell us your Atlassian site, the apps and how long you need. We will approve an extended evaluation, answer your security questionnaire and help with procurement paperwork.</p></div>
  <div class="ste-band__ctas"><a class="btn btn--primary" href="{mail(SUPPORT, 'Extended evaluation request', EVAL_BODY)}">Email us for an extended evaluation</a><a class="btn btn--ghost" href="security.html">Security and trust</a></div>
</div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Questions</p><h2>Trials, evaluations and buying</h2></div></div>{faq_html(faq)}</div></section>'''
    return shell("trial.html", "Free trial and extended evaluation | SC Engineering Suite", "Every SC Engineering Suite app has a 30-day free trial on the Atlassian Marketplace. Extended evaluations for tenders, pilots and security reviews on request.", body, "doc-page", ld(ORG, faq_ld(faq)))


def page_security():
    blocks = [("Runs entirely on Atlassian", "All four apps are built on Atlassian Forge. Their screens, logic and storage run on Atlassian's own platform, and they make no network calls outside Atlassian."),
              ("Your data stays in your site", "App data is kept in your Atlassian site's Forge storage, and SC Quality saves evidence as Jira attachments under your own permissions and retention."),
              ("Permissions follow Jira", "People see only the projects they can browse. Roles come from Jira permissions, and every Jira read is made as the signed-in user."),
              ("Tamper-evident records", "Report revisions, release decisions and evidence packs are sealed with SHA-256 and chained, so a change made outside the app is detected."),
              ("No individual monitoring", "SC DeliveryLens works at team level only and stores no people's names or account IDs. The apps contain no advertising or tracking."),
              ("Security process", "Dependencies are scanned automatically on every change and weekly. We follow Atlassian's security bug fix policy and incident notification guidelines, and we have a named security contact.")]
    bl = "".join(f'<div class="p-feature"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in blocks)
    docs = [("Security and data handling", DOCS + "sc-quality/security/"), ("Data processing agreement", DOCS + "sc-quality/dpa/"), ("Service level agreement", DOCS + "sc-quality/sla/"), ("Privacy", "https://scsoftwarehq.com/privacy/"), ("Security overview", DOCS + "security/")]
    dl = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in docs)
    q_link = mail(SUPPORT, "Security questionnaire for SC Engineering Suite", "Hi SC Software,\n\nPlease find our vendor security questionnaire attached or linked below.\n\nCompany:\nApps:\nDeadline:\n\nThanks,\n")
    body = page_hero("Security and trust", "Built so your security team can say yes",
                     "What the apps can see, where data lives, and how we handle security. Everything a reviewer usually asks, in one place.") + f'''
<section class="section"><div class="wrap"><div class="p-features">{bl}</div></div></section>
<section class="section"><div class="wrap ste-who"><div><p class="eyebrow">Documents</p><h2>For your review</h2><ul class="ste-doclist">{dl}</ul></div>
<div class="ste-who__cta"><a class="btn btn--primary" href="{q_link}">Send us your questionnaire</a><a class="btn btn--ghost" href="{mail(SECURITY, 'Security report')}">Report a vulnerability</a></div></div></section>
{trial_band("security-band")}'''
    return shell("security.html", "Security and trust | SC Engineering Suite for Jira", "How SC Engineering Suite apps for Jira handle data: run on Atlassian Forge, no outside calls, permissions follow Jira, sealed records, DPA and SLA.", body, "doc-page", ld(ORG))


def page_compare():
    rows = [("Where testing lives", "On the Jira story: acceptance criteria, tests, runs and evidence", "Usually in separate test issues, plans, cycles and folders"),
            ("Setup", "No new issue types, fields, plans or cycles", "Often needs test issue types, schemes or project configuration"),
            ("Test completion report", "Worked out automatically for a story, sprint, release, epic or any JQL", "Built from test executions and cycles, often with dashboards"),
            ("Evidence", "Saved as Jira attachments under your site's permissions", "Varies by tool"),
            ("Where data is processed", "Entirely on Atlassian Forge, no outside calls", "Varies; some tools use their own cloud services"),
            ("Moving from another tool", "Import from Xray, Zephyr and TestRail exports, Excel, Word or CSV", "-")]
    tr = "".join(f"<tr><th scope=\"row\">{E(a)}</th><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in rows)
    q = BY_ID["sc-quality"]
    body = page_hero("Compare", "SC Quality compared with repository-style test tools",
                     "Zephyr and Xray are established, capable test management tools for Jira. SC Quality takes a different approach: testing on the story, with reports worked out for you. Here is an honest comparison of the approaches so you can choose what fits.") + f'''
<section class="section"><div class="wrap"><div class="ste-table-wrap"><table class="ste-table"><thead><tr><th scope="col"></th><th scope="col">SC Quality</th><th scope="col">Repository-style tools (for example Zephyr, Xray)</th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="ste-note">Based on each approach in general. Features of other products change; check their current documentation. Zephyr and Xray are trademarks of their respective owners.</p></div></section>
<section class="section"><div class="wrap"><div class="p-features">
  <div class="p-feature"><h3>Choose SC Quality if</h3><p>You want testing to stay on the story, a test completion report without building one, and a tool that runs entirely on Atlassian with nothing extra to configure.</p></div>
  <div class="p-feature"><h3>Choose a repository-style tool if</h3><p>You need large, separately managed test repositories with formal plans and cycles across many teams, and you are happy to maintain that structure.</p></div>
</div></div></section>
<section class="section"><div class="wrap"><div class="ste-band"><div><p class="eyebrow">Switching</p><h2>Bring your tests with you</h2><p>Import Xray, Zephyr or TestRail exports and run both side by side during a free trial.</p></div>
<div class="ste-band__ctas"><a class="btn btn--primary" href="{mkt(q, 'compare')}" target="_blank" rel="noopener">Try SC Quality free</a><a class="btn btn--ghost" href="{DOCS}sc-quality/migration/" target="_blank" rel="noopener">Read the migration guide</a></div></div></div></section>'''
    return shell("compare.html", "SC Quality vs Zephyr and Xray: test management for Jira compared", "An honest comparison of SC Quality's story-based test management with repository-style Jira test tools such as Zephyr and Xray.", body, "doc-page", ld(ORG))


def page_guide(g):
    a = BY_ID[g["app"]]
    secs = "".join(f"<h2>{E(t)}</h2><p>{E(p)}</p>" for t, p in g["sections"])
    st = "".join(f'<li><b>{E(t)}</b><span>{E(d)}</span></li>' for t, d in g["steps"])
    body = page_hero("Guide", E(g["h1"]), E(g["lead"])) + f'''
<section class="section doc-section"><div class="wrap doc-single"><div class="doc">{secs}
<h2>Step by step with {E(a["name"])}</h2><ol class="ste-steps ste-steps--doc">{st}</ol>
<div class="doc-cta" style="--app: {a["rgb"]}"><img src="{a["icon"]}" alt="" width="56" height="56"><div><b>{E(a["name"])} for Jira</b><p>30-day free trial on the Atlassian Marketplace. Runs entirely on Atlassian.</p></div><a class="btn btn--primary" href="{mkt(a, 'guide-' + g['slug'])}" target="_blank" rel="noopener">Try it free</a></div>
</div></div></section>'''
    howto = {"@type": "HowTo", "name": g["h1"], "step": [{"@type": "HowToStep", "name": t, "text": d} for t, d in g["steps"]]}
    art = {"@type": "Article", "headline": g["title"], "description": g["desc"], "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]}, "dateModified": TODAY}
    return shell(g["slug"] + ".html", g["title"], g["desc"], body, "doc-page", ld(ORG, art, howto))


def page_guides():
    cards = "".join(f'<a class="ste-card" style="--app: {BY_ID[g["app"]]["rgb"]}" href="{g["slug"]}.html"><span class="ste-card__top"><img src="{BY_ID[g["app"]]["icon"]}" alt="" width="44" height="44"><span><b>{E(g["h1"])}</b><small>{E(BY_ID[g["app"]]["name"])}</small></span></span><span class="ste-card__line">{E(g["desc"])}</span><span class="ste-card__go">Read the guide</span></a>' for g in GUIDES)
    body = page_hero("Guides", "Guides for Jira teams", "Practical how-tos for testing, releasing and audit evidence in Jira Cloud.") + f'<section class="section"><div class="wrap"><div class="ste-grid ste-grid--2">{cards}</div></div></section>'
    return shell("guides.html", "Guides: testing, releases and audit evidence in Jira | SC Engineering Suite", "How-to guides for Jira Cloud teams: test management, test completion reports, release readiness and audit evidence.", body, "doc-page")


def page_404():
    body = page_hero("404", "Page not found", "That page has moved or never existed.", '<div class="hero-ctas"><a class="btn btn--primary" href="/">SC Engineering Suite</a><a class="btn btn--ghost" href="https://docs.scsoftwarehq.com/">Documentation</a></div>')
    return shell("404.html", "Page not found | SC Engineering Suite", "This page could not be found.", body, "doc-page", robots="noindex")


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(text)
    return rel


pages = [write("index.html", page_home())]
pages += [write(a["page"], page_app(a)) for a in APPS]
pages += [write("trial.html", page_trial()), write("security.html", page_security()), write("compare.html", page_compare()), write("guides.html", page_guides())]
pages += [write(g["slug"] + ".html", page_guide(g)) for g in GUIDES]
write("404.html", page_404())
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for rel in pages:
    sm.append(f"  <url><loc>{SITE}{'' if rel == 'index.html' else rel}</loc><lastmod>{TODAY}</lastmod></url>")
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm) + "\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
print("built", len(pages), "pages + 404, sitemap, robots")
