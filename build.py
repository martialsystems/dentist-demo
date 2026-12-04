#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Write the static demo site for Sorrel Bridge Family Dental, a fictional dental practice."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))
import intake_spec  # noqa: E402
ORIGIN = "https://martialsystems.github.io/dentist-demo"
NAME = "Sorrel Bridge Family Dental"
PHONE = "(463) 555-0172"
TEL = "+14635550172"
FAX = "(463) 555-0173"
EMAIL = "frontdesk@sorrelbridgedental.example"
ADDR = "240 Millrace Road"
CITY = "Sorrel Bridge, IN 46000"

HOURS = [
    ("1", "Monday", "7:30 AM – 4:30 PM"),
    ("2", "Tuesday", "9:00 AM – 7:00 PM"),
    ("3", "Wednesday", "7:30 AM – 4:30 PM"),
    ("4", "Thursday", "9:00 AM – 7:00 PM"),
    ("5", "Friday", "7:30 AM – 1:00 PM"),
    ("6", "Saturday", "8:00 AM – 12:00 PM"),
    ("0", "Sunday", "Closed"),
]
HOURS_DATA = "0:closed,1:0730-1630,2:0900-1900,3:0730-1630,4:0900-1900,5:0730-1300,6:0800-1200"


def href(current: str, page: str, anchor: str) -> str:
    if current == page:
        return f"#{anchor}"
    filename = "index.html" if page == "index" else f"{page}.html"
    return f"{filename}#{anchor}"


REVIEWS = [
    ("Sample", "Priya N.", "Before we booked the crown, the front desk printed out what my plan would pay and what I would owe. The bill matched the estimate."),
    ("Sample", "Owen H.", "I cracked a molar on a Saturday morning. They saw me before noon and told me plainly what could wait until Monday and what couldn't."),
    ("Sample", "Helen C.", "Six years since my last cleaning and I was embarrassed. Nobody lectured me. Carmen went slowly and told me what each step was before she did it."),
    ("Sample", "Marcus H.", "My son's first visit. Dr. Whitlock counted his teeth with him and let him hold the mirror. He asked when he gets to go back."),
    ("Sample", "Renee L.", "The Tuesday and Thursday evening hours are the only way I can get a cleaning without leaving work early."),
    ("Sample", "Tom B.", "Dr. Okafor went through an implant and a bridge side by side, with the cost of each, and didn't push me toward either one."),
]


POSTS = [
    ("cleaning-visit", "what-happens-at-a-cleaning-and-exam", "What happens at a cleaning and exam", "9 Nov 2026 · About a 4 minute read", "model", [400, 640, 960], 960, 720, "A model of the upper and lower teeth and gums on a table."),
    ("kids-first-visit", "your-childs-first-dental-visit", "Your child's first dental visit", "14 Aug 2026 · About a 3 minute read", "brushes", [400, 640, 960], 960, 720, "A row of children's toothbrushes in black cups on a wooden shelf."),
    ("aligner-questions", "clear-aligners-questions-to-ask-first", "Clear aligners: questions to ask first", "2 Apr 2026 · About a 3 minute read", "aligner", [400, 640, 960], 960, 720, "A clear plastic aligner tray on a white surface."),
]


POST_EX = {'cleaning-visit': 'The hygienist cleans, the dentist checks. Here is what each part of the visit is for, and why X-rays are not taken every time.', 'kids-first-visit': "The first visit is short and mostly about getting used to the chair. What to bring, and how to talk about it at home.", 'aligner-questions': "Aligners work well for many adults and teens, but not every bite. Five questions worth asking before you start."}


def hours_table() -> str:
    rows = "\n".join(
        f'<tr data-day="{n}"><th scope="row">{day}</th><td>{span}</td></tr>'
        for n, day, span in HOURS
    )
    return f'<table class="hours"><caption>Office hours</caption>{rows}</table>'


def status_badge(el_id: str = "open-status") -> str:
    """Open/closed line. site.js fills in the text from data-hours."""
    return (
        f'<p class="status" id="{el_id}" data-tz="America/Chicago" '
        f'data-hours="{HOURS_DATA}">'
        '<span class="dot" aria-hidden="true"></span><b>Open Monday to Saturday, closed Sundays</b></p>'
    )


def picture(name: str, widths: list[int], w: int, h: int, alt: str, priority: bool = False, sizes: str | None = None, eager: bool = False) -> str:
    avif = ", ".join(f"img/{name}-{x}.avif {x}w" for x in widths)
    webp = ", ".join(f"img/{name}-{x}.webp {x}w" for x in widths)
    extra = ' fetchpriority="high"' if priority else (' loading="eager" decoding="async"' if eager else ' loading="lazy" decoding="async"')
    sizes = sizes or "(min-width:1000px) 600px, calc(100vw - 2rem)"
    return (
        f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
        f'<img src="img/{name}-{widths[-1]}.webp" width="{w}" height="{h}" alt="{alt}"{extra}></picture>'
    )


def split_head(kicker: str, heading_id: str, heading: str, intro: str = "", level: str = "h2") -> str:
    intro_html = f'<p class="split-head__intro">{intro}</p>' if intro else ""
    # id lives on the block so a hash jump lands the kicker, not the heading under it.
    return (
        f'<div class="split-head" data-split-head id="{heading_id}"><div class="split-head__title"><p class="kicker">{kicker}</p>'
        f'<{level}>{heading}</{level}></div>{intro_html}</div>'
    )


def carousel(label: str, slides: list[str], auto: bool = False, single: bool = False) -> str:
    items = "".join(f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(slides)}">{s}</div>' for i, s in enumerate(slides))
    cls = "carousel single" if single else "carousel"
    return (
        f'<div class="{cls}" role="region" aria-roledescription="carousel" aria-label="{label}"{" data-auto" if auto else ""}>'
        f'<div class="track" tabindex="0" data-layout-ignore>{items}</div>'
        '<div class="car-nav"><button type="button" class="car-btn" data-dir="-1" aria-label="Previous">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
        '<button type="button" class="car-btn" data-dir="1" aria-label="Next">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div></div>'
    )


def review_card(src: str, name: str, text: str, h: str = "h3") -> str:
    return f'<article class="review"><span class="source">{src}</span><{h}>{name}</{h}><p>{text}</p></article>'


def review_carousel() -> str:
    return carousel("Patient reviews", [review_card(*r) for r in REVIEWS], auto=True)


def post_card(page, anchor, title, meta, img, widths, w, h, alt) -> str:
    return (
        f'<article class="post-card">{picture(img, widths, w, h, alt, sizes="(min-width:1000px) 640px, 90vw")}'
        f'<div class="pc-b"><p class="pc-d">{meta}</p><h3 class="pc-t"><a href="{page}.html#{anchor}">{title}</a></h3>'
        f'<p class="pc-x">{POST_EX[page]}</p><span class="pc-more" aria-hidden="true">Read the post →</span></div></article>'
    )


def post_carousel() -> str:
    return carousel("Blog posts", [post_card(*p) for p in POSTS], single=True)


TOOTH_D = ("M17 10c-4.8 0-7.5 3.6-7.5 8.6 0 4.4 1.8 7.2 2.8 11.4 1 4 1.5 9 4.7 9 2.8 0 3.3-4.6 4.3-7.8.6-1.9 1.3-2.8 2.7-2.8s2.1.9 2.7 2.8"
           "c1 3.2 1.5 7.8 4.3 7.8 3.2 0 3.7-5 4.7-9 1-4.2 2.8-7 2.8-11.4 0-5-2.7-8.6-7.5-8.6-2.8 0-4.4 1.6-7 1.6S19.8 10 17 10z")
MARK = ('<svg class="brand__mark" viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false">'
        '<rect width="48" height="48" rx="12" fill="#0f5f63"/>'
        f'<path d="{TOOTH_D}" fill="#fff"/>'
        '<path d="M40.5 4.5l1.2 2.8 2.8 1.2-2.8 1.2-1.2 2.8-1.2-2.8-2.8-1.2 2.8-1.2z" fill="#f2b84b"/></svg>')


NAV = [
    ("Services", "services", "services"),
    ("Our team", "team", "our-team"),
    ("Insurance", "insurance", "insurance"),
    ("FAQ", "faq", "faq"),
    ("Reviews", "reviews", "reviews"),
    ("Blog", "blog", "blog"),
    ("Gallery", "gallery", "gallery"),
]


def nav(current: str) -> str:
    more = NAV + [
        ("Contact", "contact", "contact"),
        ("New patient forms", "health-history", "new-patient-forms"),
        ("Request an appointment", "appointment", "request-an-appointment"),
    ]
    def link(label, p, a):
        cur = ' aria-current="page"' if p == current and p != "index" else ""
        return f'<a href="{href(current, p, a)}"{cur}>{label}</a>'
    desk = "\n".join(link(*i) for i in NAV)
    mob = "\n".join(link(*i) for i in more)
    phone_svg = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
    return f'''<header class="site-nav" data-nav><div class="container">
<a class="brand" href="{href(current, "index", "top")}">{MARK}<span class="brand__name"><b>Sorrel Bridge</b><small>Family Dental</small></span></a>
<nav class="site-nav__links" aria-label="Main">{desk}</nav>
<a class="hcall" href="tel:{TEL}">{PHONE}</a>
<a class="hcall-icon" href="tel:{TEL}" aria-label="Call {PHONE}">{phone_svg}</a>
<a class="button button--sm hreq" href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a>
<details class="menu"><summary data-menu>Menu</summary><nav class="drop" aria-label="Menu">{mob}</nav></details>
</div></header>'''


def footer(current: str) -> str:
    def a(label, page, anchor):
        return f'<li><a href="{href(current, page, anchor)}">{label}</a></li>'

    return f'''<footer class="site-footer"><div class="container">
<div class="cols">
<div class="foot-id"><a class="brand-link foot-brand" href="{href(current, "index", "top")}">{MARK}<span class="foot-name">{NAME}</span></a>
<p>Cleanings, fillings, crowns, and same-day emergency visits for the whole family.</p></div>
<div><h2>The office</h2>
<p>{ADDR}<br>{CITY}</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><span class="foot-email">{EMAIL}</span></p></div>
<div><h2>Patients</h2><ul>
{a("New patient forms", "health-history", "new-patient-forms")}
{a("Financing and membership", "insurance", "financing")}
{a("Contact", "contact", "contact")}
{a("Accessibility", "accessibility", "accessibility")}
{a("Notice of privacy practices", "privacy", "notice-of-privacy-practices")}
{a("Photo credits", "gallery", "photo-credits")}
</ul></div>
</div>
<div class="fine"><p>{NAME} is a fictional practice. Its dentists, address, phone number, email, and reviews are made up, and nothing on this site is medical or dental advice. Photos are real, from Wikimedia Commons, and listed under <a href="{href(current, "gallery", "photo-credits")}">Photo credits</a>. Demo site by <a href="https://martialwebstudios.com/">Martial Web Studios</a>.</p></div>
</div></footer>'''


def mws_dock(current: str) -> str:
    """Martial Web Studios contact dock. Call and Request live in the header and hero,
    so the dock only carries Visit and Chat. Chat is filled in by chat-widget.js."""
    visit = "#visit" if current == "index" else href(current, "contact", "visit")
    pin_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 21s-6-5.2-6-10a6 6 0 1 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>'
    chat_svg = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/></svg>'
    return f"""<nav class="mws-dock" aria-label="Contact options"><a class="mws-dock-i" href="{visit}">{pin_svg}<span>Visit</span></a>
<button type="button" class="mws-dock-i mws-dock-chat" hidden aria-haspopup="dialog" aria-expanded="false" aria-label="Chat with {NAME}">{chat_svg}
<span>Chat</span></button></nav>"""


def layout(current: str, title: str, description: str, body: str, extra_head: str = "") -> str:
    filename = "index.html" if current == "index" else f"{current}.html"
    canonical = ORIGIN + "/" if current == "index" else f"{ORIGIN}/{filename}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="stylesheet" href="style.css">
{extra_head}</head>
<body id="top">
<a class="skip" href="#main">Skip to content</a>
<div class="site-chrome">
<div class="demo-bar" role="note"><div class="container"><span class="demo-tag">Demo</span> A fictional practice<span class="hide-sm">. The names, address, phone number, and reviews are made up</span>. Built by <a href="https://martialwebstudios.com/">Martial Web Studios</a>.</div></div>
<div class="alert" role="note"><div class="container"><strong>Dental emergency? Call <a href="tel:{TEL}">{PHONE}</a>.</strong> Trouble breathing or serious swelling: call <a href="tel:911">911</a>.<span class="hide-sm"> A knocked-out tooth or swelling with a fever should not wait on a web form.</span></div></div>
{nav(current)}
</div>
<main id="main">
{body}
</main>
{footer(current)}
{mws_dock(current)}
<script src="same-page.js" defer></script>
<script src="scroll-nav.js" defer></script>
<script src="site.js" defer></script>
<script src="chat-widget.js" defer data-business="{NAME}" data-accent="#0f5f63" data-config="chat-config.json" data-demo="true" data-narrow="959px" data-bottom-narrow="calc(16px + env(safe-area-inset-bottom))"></script>
</body>
</html>
'''


def local_business_ld() -> str:
    """schema.org Dentist data. Hours match HOURS above; Sunday is left out because it is closed."""
    days = {"1": "Monday", "2": "Tuesday", "3": "Wednesday", "4": "Thursday", "5": "Friday", "6": "Saturday"}
    spec = []
    for part in HOURS_DATA.split(","):
        d, span = part.split(":")
        if span == "closed":
            continue
        o, c = span.split("-")
        spec.append({"@type": "OpeningHoursSpecification", "dayOfWeek": days[d], "opens": f"{o[:2]}:{o[2:]}", "closes": f"{c[:2]}:{c[2:]}"})
    data = {
        "@context": "https://schema.org",
        "@type": "Dentist",
        "name": NAME,
        "description": "Fictional family dental practice. Demo site by Martial Web Studios; not a real business.",
        "url": ORIGIN + "/",
        "image": ORIGIN + "/img/hero-960.webp",
        "telephone": "+1-463-555-0172",
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": ADDR, "addressLocality": "Sorrel Bridge", "addressRegion": "IN", "postalCode": "46000", "addressCountry": "US"},
        "openingHoursSpecification": spec,
        "isAcceptingNewPatients": True,
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"


# Photo behind the right side of each page heading, cut on a diagonal and softly blurred. Decorative only.
PAGE_ART = {
    "services": "office", "our-team": "waiting", "insurance": "workstation", "faq": "model",
    "reviews": "waiting", "blog": "toothpaste", "gallery": "lab", "contact": "waiting",
    "new-patient-forms": "model", "request-an-appointment": "office", "accessibility": "hero",
    "privacy": "hero", "notice-of-privacy-practices": "hero", "page-not-found": "hero",
    "what-happens-at-a-cleaning-and-exam": "model", "your-childs-first-dental-visit": "brushes",
    "clear-aligners-questions-to-ask-first": "aligner",
}


def page_h(current: str, heading_id: str, heading: str, lede: str, extra: str = "") -> str:
    crumb = f'<a href="index.html">{NAME}</a>'
    art_name = PAGE_ART.get(heading_id, "office")
    art = f'<div class="page-head__art" data-layout-ignore aria-hidden="true"><img src="img/{art_name}-960.webp" alt="" width="960" height="720" loading="eager" decoding="async"></div>'
    return f'<section class="page-head page-head--art">{art}<div class="container">{split_head(crumb, heading_id, heading, "", "h1")}{extra}</div></section>'


def portrait(name: str) -> str:
    """Initials, not photos: the people are fictional, so no face stands in for them."""
    clean = re.sub(r",\s*[A-Z]+$", "", name.replace("Dr. ", ""))
    letters = "".join(w[0] for w in clean.split()[:2])
    return f'<div class="portrait mono" aria-hidden="true">{letters}</div>'


ICONS = {
    "tooth": f'<svg class="vb48" viewBox="0 0 48 48"><path d="{TOOTH_D}"/></svg>',
    "alert": '<svg viewBox="0 0 24 24"><path d="M12 3l10 18H2L12 3z"/><path d="M12 10v5M12 18h.01"/></svg>',
    "filling": '<svg viewBox="0 0 24 24"><path d="M8 4c-2.4 0-3.8 1.8-3.8 4.3 0 2.2.9 3.6 1.4 5.7.5 2 .8 4.5 2.4 4.5 1.4 0 1.7-2.3 2.2-3.9.3-1 .7-1.4 1.8-1.4s1.5.4 1.8 1.4c.5 1.6.8 3.9 2.2 3.9 1.6 0 1.9-2.5 2.4-4.5.5-2.1 1.4-3.5 1.4-5.7C19.8 5.8 18.4 4 16 4c-1.4 0-2.2.8-4 .8S9.4 4 8 4z"/><circle cx="12" cy="9" r="2"/></svg>',
    "crown": '<svg viewBox="0 0 24 24"><path d="M4 8l4 4 4-7 4 7 4-4-2 11H6L4 8z"/><path d="M6 19h12"/></svg>',
    "implant": '<svg viewBox="0 0 24 24"><path d="M7 3h10c0 3-2 5-5 5S7 6 7 3z"/><path d="M9 10h6M9.5 13h5M10 16h4M11 19h2M12 8v13"/></svg>',
    "sparkle": '<svg viewBox="0 0 24 24"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3z"/><path d="M19 16l.7 1.8 1.8.7-1.8.7L19 21l-.7-1.8-1.8-.7 1.8-.7L19 16z"/></svg>',
    "aligner": '<svg viewBox="0 0 24 24"><path d="M3 9c0 6 4 10 9 10s9-4 9-10"/><path d="M6 9c0 4 2.7 7 6 7s6-3 6-7"/><path d="M3 9h3M18 9h3"/></svg>',
    "child": '<svg viewBox="0 0 24 24"><circle cx="12" cy="6" r="3"/><path d="M8 21v-6l-2-3 3-2h6l3 2-2 3v6M10 21v-4h4v4"/></svg>',
}


def svc_card(icon: str, page: str, anchor: str, title: str, text: str, tone: bool = False) -> str:
    cls = "card svc tone" if tone else "card svc"
    return f'<article class="{cls}"><span class="ico" aria-hidden="true">{ICONS[icon]}</span><h3><a href="{page}.html#{anchor}">{title}</a></h3><p>{text}</p></article>'


FAQ_BODY = '''<div class="span-4"><figure class="faq-photo">@@FIG@@
<figcaption>Photo: <a href="https://commons.wikimedia.org/wiki/File:Toothpasteonbrush.jpg" rel="noopener noreferrer">Thegreenj</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0" rel="noopener noreferrer">CC BY-SA 3.0</a>, cropped</figcaption></figure></div>
<div class="faq start-7">
<details><summary>How often should I have a cleaning?</summary><p>Many people come every six months. Some people come every three or four months, for example after gum treatment. The dentist will tell you which schedule fits you.</p></details>
<details><summary>Do I have to fill out forms before my visit?</summary><p>It helps, because the visit can start on time. Both options are available: fill out the form online, or <a href="forms/new-patient-intake-form.pdf" download>download the PDF form</a> and fill it on your computer, or print it and bring it in. You can find both on the <a href="health-history.html#new-patient-forms">New patient forms</a> page.</p></details>
<details><summary>What if I have a dental emergency?</summary><p>For a knocked-out tooth, or swelling with a fever, call the office right away at @@PHONE@@. If you have trouble breathing or swallowing, or serious swelling, call 911 or go to the emergency room.</p></details>
<details><summary>Do you see children?</summary><p>Yes. Kids are seen from their first tooth or first birthday, whichever comes first. Parents can stay in the room.</p></details>
<details><summary>I get nervous at the dentist. Can you help?</summary><p>Tell the front desk when you book. The team will explain each step before it happens, agree on a hand signal to stop, and book a longer visit if you want one.</p></details>
<details><summary>How often do you take X-rays?</summary><p>Only when the dentist needs them. Many adults have small bitewing X-rays about once a year, and a full set every few years. If a previous dentist has recent X-rays, they can send them over.</p></details>
<details><summary>Do you take my insurance?</summary><p>The office files claims with most dental PPO plans. Coverage varies, so the front desk will check your benefits before the visit. No insurance? See <a href="insurance.html#financing">Financing and membership</a>.</p></details>
</div>
'''


def faq_cols() -> str:
    fig = picture("toothpaste", [400, 640, 960], 960, 720, "A line of toothpaste on a toothbrush with teal bristles", sizes="(min-width:1300px) 400px, (min-width:900px) calc(33vw - 2rem), calc(100vw - 2rem)")
    return FAQ_BODY.replace("@@FIG@@", fig).replace("@@PHONE@@", f'<a href="tel:{TEL}">{PHONE}</a>')


def faq_section() -> str:
    return '<section class="section"><div class="container grid12 faq-grid">\n<div class="faq-head" id="faq"><p class="kicker">Before your visit</p><h2>FAQ</h2></div>\n' + faq_cols() + '</div></section>'


def faq_body(current: str) -> str:
    return page_h(current, "faq", "FAQ", "") + '<section class="section"><div class="container grid12 faq-grid">\n' + faq_cols() + '</div></section>'


MAP_SVG = ('<svg viewBox="0 0 480 360" role="img" aria-labelledby="sb-map-t" focusable="false"><title id="sb-map-t">Illustrated map: '
    'Sorrel Bridge Family Dental is on the north side of Millrace Road just east of Bridge Avenue, with parking behind the building.</title>'
    '<rect width="480" height="360" fill="#eef5f4"/><g fill="#e3ecd9"><rect x="24" y="88" width="152" height="84" rx="10"/><rect x="330" y="250" width="128" height="88" rx="10"/></g>'
    '<path d="M-10 300C70 270 120 330 200 312s130-70 210-60 80 30 90 28" fill="none" stroke="#c4e0dc" stroke-width="20" stroke-linecap="round"/>'
    '<g fill="none" stroke-linecap="square"><g stroke="#cfdcda" stroke-width="30"><path d="M0 200h480M0 60h480M200 0v360M400 0v360"/></g>'
    '<g stroke="#fff" stroke-width="24"><path d="M0 200h480M0 60h480M200 0v360M400 0v360"/></g></g>'
    '<path d="M0 200h480" stroke="#e6eeed" stroke-width="1.5" stroke-dasharray="10 10"/>'
    '<g fill="#fafbfc" stroke="#c3d0ce"><rect x="236" y="92" width="130" height="34" rx="2"/><rect x="40" y="226" width="120" height="44" rx="3"/><rect x="236" y="226" width="80" height="44" rx="3"/></g>'
    '<path d="M252 92v34M268 92v34M284 92v34M300 92v34M316 92v34M332 92v34M348 92v34" stroke="#d3dedc"/>'
    '<rect x="226" y="134" width="156" height="44" rx="4" fill="#fff" stroke="#0f5f63" stroke-width="2.5"/>'
    '<path d="M248 172c0 0-13-11-13-20a13 13 0 0 1 26 0c0 9-13 20-13 20z" fill="#0f5f63"/><circle cx="248" cy="152" r="5" fill="#f2b84b"/>'
    '<g font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="14" fill="#3e4f4e">'
    '<text x="16" y="195">Millrace Rd</text><text x="16" y="55">Sorrel St</text>'
    '<text x="195" y="350" transform="rotate(-90 195 350)">Bridge Ave</text><text x="395" y="350" transform="rotate(-90 395 350)">Elm Ave</text>'
    '<text x="374" y="114" font-weight="700">P</text><text x="40" y="326" fill="#2f6f6a" font-style="italic">Sorrel Creek</text>'
    '<text x="68" y="136" fill="#5d7a4c">Mill Park</text>'
    '<text x="268" y="152" font-size="12.5" font-weight="700" fill="#0f5f63">Sorrel Bridge</text>'
    '<text x="268" y="168" font-size="12.5" font-weight="700" fill="#0f5f63">Family Dental</text></g></svg>')


def index_body() -> str:
    hero = picture("hero", [640, 960, 1280, 1600], 1600, 900, "A dental treatment room with a reclining chair, an overhead light, and wood cabinets.", priority=True, sizes="100vw")
    gallery = [
        ("office", [400, 640, 960, 1200], 1200, 900, "A bright treatment room with a dental chair by the window.", "A treatment room."),
        ("chairtowel", [400, 640, 960, 1200], 1200, 900, "A dental chair with an orange towel over the back, next to the instrument tray.", "Ready for the next patient."),
        ("waiting", [400, 640, 960, 1200], 1200, 900, "A waiting room with black chairs and a wall-mounted TV.", "The waiting room."),
    ]
    figs = "".join(f'<figure class="photo">{picture(n, ws, w, h, alt, sizes="(min-width:1000px) 400px, (min-width:700px) 50vw, " + ("calc(100vw - 2rem)" if i == 0 else "calc(50vw - 1.5rem)"))}</figure>' for i, (n, ws, w, h, alt, cap) in enumerate(gallery))
    return f'''<section class="hero" data-hero>
<div class="hero__media">{hero}</div>
<div class="container"><div class="hero__text">
<p class="kicker">Family dentistry in Sorrel Bridge</p>
<h1 id="sorrel-bridge-family-dental">{NAME}</h1>
<p class="lede">Cleanings, fillings, crowns, implants, and same-day visits for dental emergencies. Early mornings, two evenings a week, and Saturday mornings. New patients of every age are welcome.</p>
<div class="acts">
<a class="button" href="appointment.html#request-an-appointment">Request an appointment</a>
<a class="button button--ghost" href="tel:{TEL}">Call {PHONE}</a>
</div>
<div class="hero-meta">{status_badge()}<span>{ADDR}, Sorrel Bridge</span><span>First visit? Fill out the <a href="health-history.html#new-patient-forms">New patient forms</a></span></div>
</div></div>
</section>
<section class="section"><div class="container">
{split_head("What we do", "services", "Services")}
<div class="card-grid four">
{svc_card("tooth", "services", "cleanings-and-exams", "Cleanings and exams", "A cleaning by the hygienist and a check of your teeth, gums, and bite. Plan on about an hour.")}
{svc_card("alert", "services", "emergency-dental", "Emergency dental", "A knocked-out tooth, a broken tooth, or swelling with a fever: call the office the same day.", tone=True)}
{svc_card("filling", "services", "fillings", "Fillings", "Tooth-colored fillings, usually done in one visit.")}
{svc_card("crown", "services", "crowns-and-bridges", "Crowns and bridges", "Covers for cracked or weak teeth, and bridges to fill a gap.")}
{svc_card("implant", "services", "dental-implants", "Dental implants", "A long-term way to replace a missing tooth, planned and restored here.")}
{svc_card("sparkle", "services", "teeth-whitening", "Teeth whitening", "Take-home trays or a single visit in the office.")}
{svc_card("aligner", "services", "clear-aligners", "Clear aligners", "Removable clear trays that straighten teeth, for adults and teens who qualify.")}
{svc_card("child", "services", "kids-dentistry", "Kids' dentistry", "Gentle first visits from the first tooth, plus sealants and fluoride.")}
</div>
<p class="more-line">No dental insurance? See <a href="insurance.html#financing">Financing and membership</a>.</p>
</div></section>
<section class="section section--panel"><div class="container">
{split_head("Inside the office", "gallery", "Gallery", "This is where your own photos go: the treatment rooms, the front desk, the waiting room and your team. Real photos of the office help nervous patients feel at ease before their first visit.")}
<div class="photo-grid three">{figs}</div>
<p class="more-line">More photos in <a href="gallery.html#gallery">Gallery</a>.</p>
</div></section>
<section class="section"><div class="container">
{split_head("The people you'll see", "our-team", "Our team")}
<div class="team-row">
<article class="tm">{portrait("Dr. Nadia Okafor, DDS")}<h3>Dr. Nadia Okafor, DDS</h3><p class="role">Dentist</p><p>Crowns, bridges, implant restorations, and whitening.</p></article>
<article class="tm">{portrait("Dr. Ben Whitlock, DMD")}<h3>Dr. Ben Whitlock, DMD</h3><p class="role">Dentist</p><p>Kids' visits, clear aligners, and emergency care.</p></article>
<article class="tm">{portrait("Carmen Reyes, RDH")}<h3>Carmen Reyes, RDH</h3><p class="role">Dental hygienist</p><p>Cleanings, gum care, and X-rays.</p></article>
<article class="tm">{portrait("Lena Marsh")}<h3>Lena Marsh</h3><p class="role">Front desk and insurance</p><p>Scheduling, benefits checks, and payment plans.</p></article>
</div>
<p class="more-line">Full bios are on <a href="team.html#our-team">Our team</a>.</p>
</div></section>
<section class="section section--tint"><div class="container">
{split_head("Sample reviews", "reviews", "Reviews")}
{review_carousel()}
<p class="more-line">Read them all on <a href="reviews.html#reviews">Reviews</a>.</p>
</div></section>
{faq_section()}
<section class="section section--panel"><div class="container">
{split_head("From the office", "blog", "Blog")}
{post_carousel()}
</div></section>
<section class="section"><div class="container">
{split_head("Find us", "visit", "Visit")}
<div class="visit grid12">
<div class="span-5 visit__info">
<div class="visit-card">{status_badge("visit-status")}
<p class="visit-card__addr">{ADDR}<br>{CITY}</p>
<div class="acts"><a class="button" href="appointment.html#request-an-appointment">Request an appointment</a><a class="button button--ghost" href="tel:{TEL}">Call {PHONE}</a></div>
</div>
<h3 class="visit__hours">Office hours</h3>{hours_table()}
</div>
<figure class="start-7 visit__map-art" aria-label="Illustrated map">{MAP_SVG}</figure>
</div>
</div></section>'''


SERVICE_JUMPS = [
    ("Cleanings and exams", "cleanings-and-exams"),
    ("Emergency dental", "emergency-dental"),
    ("Fillings", "fillings"),
    ("Crowns and bridges", "crowns-and-bridges"),
    ("Dental implants", "dental-implants"),
    ("Teeth whitening", "teeth-whitening"),
    ("Clear aligners", "clear-aligners"),
    ("Kids' dentistry", "kids-dentistry"),
]


def services_body(current: str) -> str:
    chips = '<ul class="chips">' + "".join(f'<li><a href="#{a}">{t}</a></li>' for t, a in SERVICE_JUMPS) + "</ul>"
    sz = "(min-width:900px) 480px, calc(100vw - 2rem)"
    def pic(name, alt, priority=False):
        return picture(name, [400, 640, 960, 1200], 1200, 900, alt, priority=priority, sizes=sz)
    model = pic("model", "A model of the upper and lower teeth and gums on a table.", priority=True)
    tools = pic("workstation", "Dental instruments standing in a cup at a workstation.")
    crown = pic("crown", "A single tooth-colored zirconia crown on a stand.")
    implant = pic("implants", "Gloved hands holding a model of a jaw with dental implants.")
    white = pic("whitening", "Gloved hands preparing whitening trays and a syringe of gel.")
    aligner = pic("aligner", "A clear plastic aligner tray on a white surface.")
    kids = pic("brushes", "A row of children's toothbrushes in cups on a shelf.")
    return page_h(
        current, "services", "Services",
        "Cleanings, fillings, crowns, implants, whitening, clear aligners, and care for kids in one office.",
        chips,
    ) + f'''
<section class="section"><div class="container">
<div class="feature">
<div class="feature__text"><h2 id="cleanings-and-exams">Cleanings and exams</h2>
<p>The hygienist cleans off the buildup that brushing misses, then polishes and flosses. The dentist checks each tooth, your gums, your bite, and the soft tissue of your mouth, and looks over any X-rays that were due.</p>
<p>Plan on about an hour for a first visit and 45 minutes after that. You leave knowing whether anything needs treatment, what it would cost with your plan, and when to come back.</p></div>
<figure class="photo feature__side">{model}</figure>
</div>
<div class="feature feature--flip">
<div class="feature__text"><h2 id="emergency-dental">Emergency dental</h2>
<p>Call {PHONE} as early in the day as you can. The office holds time every day for patients in pain, including new patients. If the office is closed, the recording says who to call.</p>
<p>If you have trouble breathing or swallowing, or serious swelling in your face or neck, call 911 or go to the emergency room. The <a href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a> page is for routine visits only.</p></div>
<aside class="feature__side"><div class="side-card warn"><h3>Call the office right away for</h3><ul>
<li>A knocked-out tooth</li>
<li>Swelling with a fever</li>
<li>A broken or cracked tooth</li>
<li>A toothache that keeps you up at night</li>
</ul><p><strong>Trouble breathing or serious swelling: call <a href="tel:911">911</a>.</strong></p></div></aside>
</div>
<div class="feature">
<div class="feature__text"><h2 id="fillings">Fillings</h2>
<p>Small cavities are filled with tooth-colored material that is matched to the shade of your tooth. Most fillings take one visit of under an hour, and you can eat once the numbness wears off.</p>
<p>Older silver fillings are not replaced just because of their color. The dentist will tell you if one is cracked or leaking.</p></div>
<figure class="photo feature__side">{tools}</figure>
</div>
<div class="feature feature--flip">
<div class="feature__text"><h2 id="crowns-and-bridges">Crowns and bridges</h2>
<p>A crown covers a tooth that is cracked, worn down, or weak after a large filling or a root canal. A bridge fills the gap from a missing tooth by attaching to the teeth on either side.</p>
<p>Both are made with a dental lab and fitted over two visits, with a temporary in between. You get a written estimate before the first visit.</p></div>
<figure class="photo feature__side">{crown}</figure>
</div>
<div class="feature">
<div class="feature__text"><h2 id="dental-implants">Dental implants</h2>
<p>An implant replaces the root of a missing tooth, and a crown goes on top. The dentists plan the implant with a 3D scan, work with a local oral surgeon who places it, and make the crown here once it has healed.</p>
<p>Dentures and partials are also made here, including dentures that snap onto implants. You'll see the options side by side, with the cost and the number of visits for each.</p></div>
<figure class="photo feature__side">{implant}</figure>
</div>
<div class="feature feature--flip">
<div class="feature__text"><h2 id="teeth-whitening">Teeth whitening</h2>
<p>Take-home whitening uses trays made from a scan of your teeth and a gel you wear for a short time each day for about two weeks. In-office whitening takes one visit of about 90 minutes.</p>
<p>Whitening does not change the color of crowns or fillings, so the dentist checks for those first. Some people have short-term sensitivity, and the dentist will tell you how to manage it.</p></div>
<figure class="photo feature__side">{white}</figure>
</div>
<div class="feature">
<div class="feature__text"><h2 id="clear-aligners">Clear aligners</h2>
<p>Clear aligners are a series of removable plastic trays that move teeth a little at a time. You wear them most of the day and switch to a new set every week or two. Treatment often takes six months to a year and a half.</p>
<p>They work well for crowding and gaps in many adults and teens. Bigger bite problems are referred to an orthodontist. A retainer afterward keeps teeth from drifting back.</p></div>
<figure class="photo feature__side">{aligner}</figure>
</div>
<div class="feature feature--flip">
<div class="feature__text"><h2 id="kids-dentistry">Kids' dentistry</h2>
<p>Kids are seen from their first tooth or first birthday. The first visits are short: counting teeth, a look at how they are coming in, and tips for brushing at home. Parents can stay in the room.</p>
<p>Older kids get cleanings, sealants on the back teeth, and fluoride. Dr. Whitlock also watches how the adult teeth come in and will say if an orthodontist should take a look.</p></div>
<figure class="photo feature__side">{kids}</figure>
</div>
</div></section>'''


CREDITS = json.loads((ROOT / "img" / "credits.json").read_text(encoding="utf-8"))


def gallery_body(current: str) -> str:
    pics = [
        ("hero", [640, 960, 1280, 1600], 1600, 900, "A dental treatment room with a reclining chair, an overhead light, and wood cabinets.", "A treatment room.", True),
        ("office", [400, 640, 960, 1200], 1200, 900, "A bright treatment room with a dental chair by the window.", "A bright treatment room.", False),
        ("chairtowel", [400, 640, 960, 1200], 1200, 900, "A dental chair with an orange towel over the back, next to the instrument tray.", "Ready for the next patient.", False),
        ("waiting", [400, 640, 960, 1200], 1200, 900, "A waiting room with black chairs and a wall-mounted TV.", "The waiting room.", False),
        ("workstation", [400, 640, 960, 1200], 1200, 900, "Dental instruments standing in a cup at a workstation.", "Instruments at a workstation.", False),
        ("lab", [400, 640, 960, 1200], 1200, 900, "Dentures and partial dentures laid out on a white table.", "Dentures and partials.", False),
        ("model", [400, 640, 960, 1200], 1200, 900, "A model of the upper and lower teeth and gums on a table.", "A dental model.", False),
    ]
    figs = "".join(
        f'<figure class="photo{" wide" if wide else ""}">{picture(n, w, iw, ih, a, priority=wide, sizes="(min-width:1300px) 1240px, (min-width:700px) calc(100vw - 3.5rem), calc(100vw - 2rem)" if wide else "(min-width:1300px) 604px, (min-width:700px) calc(50vw - 2.75rem), calc(100vw - 2rem)")}</figure>'
        for n, w, iw, ih, a, c, wide in pics
    )
    credits = "".join(
        f'<li><b>{cap}</b><span><a href="{page}" rel="noopener noreferrer">{who}</a>, <a href="{lu}" rel="noopener noreferrer">{lic}</a>, cropped and resized</span></li>'
        for cap, page, who, lic, lu in CREDITS
    )
    return page_h(current, "gallery", "Gallery", "") + f'''
<section class="section"><div class="container">
<p class="gallery-intro">This is where your own photos go: the treatment rooms, the front desk, the waiting room and your team. Real photos of the office help nervous patients feel at ease before their first visit. The photos below are stand-ins.</p>
<div class="photo-grid">{figs}</div>
</div></section>
<section class="section section--panel"><div class="container">
{split_head("Real photos, fictional practice", "photo-credits", "Photo credits", "These are real photos from Wikimedia Commons, used under their Creative Commons licenses, which require this credit. They were not taken at this practice, because the practice doesn't exist, and no patients are shown.")}
<ul class="facts credits">{credits}</ul>
</div></section>'''


STAFF = [
    ("Carmen Reyes, RDH", "Dental hygienist", [
        "Carmen does cleanings, deep cleanings, and X-rays, and measures gum health at every visit.",
        "If you haven't been in a while, tell her. She'll go at your pace and explain each step first.",
    ]),
    ("Lena Marsh", "Front desk and insurance", [
        "Lena schedules visits, checks your dental benefits before you come in, and files claims.",
        "She writes up estimates for larger treatment and sets up the membership plan and payment plans.",
    ]),
]


def team_body(current: str) -> str:
    staff = "".join(
        f'<article>{portrait(name)}<h2>{name}</h2><p class="role">{role}</p>' + "".join(f"<p>{p}</p>" for p in paras) + "</article>"
        for name, role, paras in STAFF
    )
    return page_h(
        current, "our-team", "Our team",
        "Two dentists, a hygienist, and the front desk.",
    ) + f'''
<section class="section"><div class="container">
<article class="doc">{portrait("Dr. Nadia Okafor, DDS")}<div class="prose">
<h2>Dr. Nadia Okafor, DDS</h2><p class="role">Dentist</p>
<p>Dr. Okafor sees patients Monday, Wednesday, Friday, and Saturday mornings. Her focus is crowns, bridges, implant crowns, dentures, and whitening. Implants are placed by a local oral surgeon, and she plans the case and makes the final crown.</p></div></article>
<article class="doc">{portrait("Dr. Ben Whitlock, DMD")}<div class="prose">
<h2>Dr. Ben Whitlock, DMD</h2><p class="role">Dentist</p>
<p>Dr. Whitlock works Tuesday through Thursday, including both evening clinics. He sees most of the practice's kids, does clear aligner treatment, and handles many of the same-day emergency visits.</p></div></article>
<div class="staff">{staff}</div>
</div></section>'''


def insurance_body(current: str) -> str:
    return page_h(
        current, "insurance", "Insurance",
        "Dental insurance, the membership plan, and financing.",
    ) + f'''
<section class="section"><div class="container grid12">
<div class="span-7 prose">
<h2 id="dental-insurance">Dental insurance</h2>
<p>The office files claims with most dental PPO plans and is in network with many of them. If the office is out of network with your plan, the claim is still filed for you, and the plan pays its out-of-network share.</p>
<p>Most plans pay more for cleanings and X-rays than for fillings and crowns, and many have a yearly maximum. Before larger treatment, the front desk sends the plan a pre-estimate and gives you a written copy of what you are likely to owe. Coverage varies from plan to plan, so call {PHONE} with your plan details before the visit.</p>
<h2 id="financing">Financing and membership</h2>
<p><b>Membership plan.</b> Patients without dental insurance can join the in-office membership plan. One yearly fee covers two cleanings and exams, the X-rays that are due, and a discount on other treatment. There are no waiting periods and no yearly maximum.</p>
<p><b>Monthly payments.</b> Larger treatment can be split into monthly payments through a patient financing company, with approval. The front desk can help you apply before the visit, and some plans have no interest if paid within a set time.</p>
<p>Ask for a written estimate any time. Prices on a live site would be listed here.</p>
</div>
<aside class="start-9"><div class="side-card"><h2 id="payment">Payment</h2>
<p>Your share is collected at the visit. The office takes cash, checks, credit and debit cards, and health savings (HSA) or flexible spending (FSA) cards.</p></div></aside>
</div></section>'''


def reviews_body(current: str) -> str:
    cards = "".join(review_card(src, name, text, "h2") for src, name, text in REVIEWS)
    return page_h(
        current, "reviews", "Reviews",
        "Sample reviews for a fictional practice.",
    ) + f'''
<section class="section"><div class="container">
<div class="review-grid">{cards}</div>
<p class="note-small">Sample reviews written for this demo. They are not from real patients. A live site would quote real reviews with permission.</p>
</div></section>'''


def blog_body(current: str) -> str:
    cards = "".join(post_card(*p).replace("<h3", "<h2").replace("</h3>", "</h2>") for p in POSTS)
    return page_h(
        current, "blog", "Blog",
        "Short notes from the office. General information, not dental advice.",
    ) + f'''
<section class="section"><div class="container">
<div class="card-grid three">{cards}</div>
</div></section>'''


def post(current, heading_id, heading, date, paragraphs, figure=""):
    body = "\n".join(f"<p>{p}</p>" for p in paragraphs)
    others = "".join(f'<li><a href="{pg}.html#{a}">{t}</a></li>' for pg, a, t, *_ in POSTS if pg != current)
    for pg, _a, _t, _m, img, ws, w, h, alt in POSTS:
        if pg == current and not figure:
            figure = picture(img, ws, w, h, alt, sizes="(min-width:1000px) 760px, 100vw", eager=True)
    fig = f'<figure class="article-fig">{figure}</figure>' if figure else ""
    return page_h(current, heading_id, heading, "", f'<p class="post-date">{date}</p>') + f'''
<section class="section"><div class="container grid12">
<article class="span-8 prose">{fig}{body}</article>
<aside class="start-9"><h2 class="kicker">More from the blog</h2><ul class="aside-list">{others}<li><a href="blog.html#blog">Blog</a></li></ul></aside>
</div></section>'''


def contact_body(current: str) -> str:
    return page_h(
        current, "contact", "Contact",
        "Call for anything urgent, or for anything you'd rather talk through.",
    ) + f'''
<section class="section"><div class="container grid12">
<div class="span-5"><h2 id="phone-and-address">Phone and address</h2><ul class="facts">
<li><b>Phone</b><a href="tel:{TEL}">{PHONE}</a></li>
<li><b>Email</b><span>{EMAIL}</span></li>
<li><b>Address</b><span>{ADDR}, {CITY}</span></li>
<li><b>Fax</b><span>{FAX}</span></li>
<li><b>Routine visits</b><a href="{href(current, "appointment", "request-an-appointment")}">Request an appointment</a></li>
</ul>
<p class="note-small">Please don't email X-rays, symptoms, or other health details. Call the office instead.</p></div>
<div class="start-7"><h2 id="visit">Visit</h2>{hours_table()}</div>
</div></section>'''


def appointment_body(current: str) -> str:
    return page_h(
        current,
        "request-an-appointment",
        "Request an appointment",
        "Tell the desk what kind of routine visit you want and when works for you.",
    ) + f'''<section class="section"><div class="container grid12">
<div class="span-7">
<p class="demo-note" id="appt-note"><b>Nothing you type is sent or saved.</b> Please leave symptoms out of a scheduling request, and call {PHONE} if you are in pain.</p>
<div id="appt-ui">
<div class="fld"><label for="appt-name">Name</label><input id="appt-name" name="name" type="text" autocomplete="name"></div>
<div class="fld"><label for="appt-phone">Phone</label><input id="appt-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" aria-describedby="appt-err"></div>
<fieldset class="fld"><legend>Visit type</legend>
<label class="check"><input type="radio" name="visit" value="Cleaning"> Cleaning and exam</label>
<label class="check"><input type="radio" name="visit" value="Child"> A child's visit</label>
<label class="check"><input type="radio" name="visit" value="Consult"> Talk about crowns, implants, aligners, or whitening</label>
</fieldset>
<div class="cols-2">
<div class="fld"><label for="appt-day">Day</label><select id="appt-day"><option>First open</option><option>Monday</option><option>Tuesday</option><option>Wednesday</option><option>Thursday</option><option>Friday</option><option>Saturday</option></select></div>
<div class="fld"><label for="appt-time">Time of day</label><select id="appt-time"><option>Any</option><option>Early morning, 7:30 AM</option><option>Morning</option><option>Afternoon</option><option>Evening, Tue or Thu</option><option>Saturday morning</option></select></div>
</div>
<button class="button" type="button" id="appt-finish">Finish on this device</button>
<p class="err" id="appt-err" role="alert"></p>
<div class="done" id="appt-done" hidden tabindex="-1"><h2>Nothing was sent</h2><p>The fields were cleared and no copy was kept. Call {PHONE} to book.</p>
<p><a href="index.html">{NAME}</a></p></div>
</div>
</div>
<aside class="start-9">
<div class="side-card warn"><p><strong>Trouble breathing or serious swelling? Call <a href="tel:911">911</a>.</strong> For a knocked-out tooth or swelling with a fever, call the office now at <a href="tel:{TEL}">{PHONE}</a>. Don't use this page.</p></div>
<div class="side-card"><p>First visit? Fill out the <a href="{href(current, "health-history", "new-patient-forms")}">New patient forms</a> online, or download the PDF, before you come in.</p></div>
</aside>
</div></section>'''


def _t(fid, label, kind="text", autocomplete="off", hint="", extra=""):
    h = f' <span class="hint">{hint}</span>' if hint else ""
    ac = f' autocomplete="{autocomplete}"'
    return f'<div class="fld"><label for="{fid}">{label}{h}</label><input id="{fid}" name="{fid}" type="{kind}"{ac}{extra}></div>'


def _ta(fid, label, rows=3):
    return f'<div class="fld"><label for="{fid}">{label}</label><textarea id="{fid}" name="{fid}" rows="{rows}" autocomplete="off"></textarea></div>'


def _cb(fid, label):
    return f'<label class="check"><input type="checkbox" id="{fid}" name="{fid}"><span>{label}</span></label>'


def _grid(items, prefix=""):
    return '<div class="check-grid">' + "".join(_cb(prefix + k, l) for k, l in items) + "</div>"


def intake_form(current: str) -> str:
    comfort = "".join(
        f'<fieldset class="fld scale-q"><legend>{lab}</legend><div class="scale"><span class="scale-end">Never</span>'
        + "".join(
            f'<label class="scale-opt"><input type="radio" name="{k}" value="{n}" aria-label="{n} of 5, {lab}"><span aria-hidden="true">{n}</span></label>'
            for n in range(1, 6)
        )
        + '<span class="scale-end">Always</span></div></fieldset>'
        for k, lab in intake_spec.COMFORT
    )
    return f"""<form class="intake" id="intake-form" action="javascript:void(0)" novalidate aria-labelledby="fill-out-online">
<div class="form-section">
<h3>Patient information</h3>
<div class="cols-2">{_t("in-name", "Patient full name", autocomplete="name")}{_t("in-dob", "Date of birth", "date", "bday")}</div>
{_t("in-guardian", "Parent or guardian", hint="if the patient is under 18")}
<div class="cols-2">{_t("in-phone", "Mobile phone", "tel", "tel", extra=' inputmode="tel"')}{_t("in-email", "Email", "email", "email")}</div>
{_t("in-street", "Street address", autocomplete="street-address")}
<div class="cols-city">{_t("in-city", "City", autocomplete="address-level2")}{_t("in-state", "State", autocomplete="address-level1")}{_t("in-zip", "ZIP", autocomplete="postal-code", extra=' inputmode="numeric"')}</div>
<fieldset class="fld"><legend>Reminders</legend>
{_cb("consent_text", "OK to text me appointment reminders")}
{_cb("consent_email", "OK to email me reminders and receipts")}
</fieldset>
<div class="cols-3">{_t("in-em-name", "Emergency contact name")}{_t("in-em-rel", "Relationship")}{_t("in-em-phone", "Emergency contact phone", "tel", extra=' inputmode="tel"')}</div>
</div>
<div class="form-section">
<h3>Insurance</h3>
{_cb("no_insurance", "No dental insurance. I will pay at my visit")}
<p class="sub">Primary dental insurance</p>
<div class="cols-2">{_t("in-den-carrier", "Carrier")}{_t("in-den-id", "Member ID")}</div>
<div class="cols-2">{_t("in-den-insured", "Insured person's name")}{_t("in-den-insured-dob", "Insured person's date of birth", "date")}</div>
<p class="sub">Secondary dental insurance, if any</p>
<div class="cols-2">{_t("in-den2-carrier", "Carrier")}{_t("in-den2-id", "Member ID")}</div>
<div class="cols-2">{_t("in-den2-insured", "Insured person's name")}{_t("in-den2-insured-dob", "Insured person's date of birth", "date")}</div>
<p class="note-s">We do not ask for a Social Security number.</p>
</div>
<div class="form-section">
<h3>Your visit</h3>
{_ta("in-reason", "What brings you in? Tell us in your own words")}
<div class="cols-2">{_t("in-last-visit", "Last dental visit", hint="month and year")}{_t("in-heard", "How did you hear about us?")}</div>
</div>
<div class="form-section">
<h3>Health history</h3>
<fieldset class="fld"><legend>I currently have</legend><div class="check-row">{_cb("have_denture", "Dentures or a partial")}{_cb("have_ortho", "Braces, aligners, or retainer")}{_cb("have_guard", "Night guard")}</div></fieldset>
<div class="cols-2">{_t("in-prev-dentist", "Previous dentist", hint="name and city")}{_t("in-last-xrays", "Date of last dental X-rays", hint="if you know")}</div>
{_t("in-physician", "Your physician", hint="name and phone, if you have one")}
{_ta("in-meds", "Medicines and supplements you take, including blood thinners and bone medicines")}
<fieldset class="fld"><legend>Tobacco</legend><div class="check-row">
<label class="check"><input type="radio" name="tobacco" value="never"><span>Never</span></label>
<label class="check"><input type="radio" name="tobacco" value="former"><span>Former</span></label>
<label class="check"><input type="radio" name="tobacco" value="current"><span>Current</span></label></div></fieldset>
<fieldset class="fld"><legend>Do you have, or have you had, any of these?</legend>{_grid(intake_spec.CONDITIONS)}</fieldset>
{_t("in-health-other", "Anything else we should know about your health")}
</div>
<div class="form-section">
<h3>Dental history</h3>
<fieldset class="fld"><legend>Any of these right now?</legend>{_grid(intake_spec.SYMPTOMS)}</fieldset>
<fieldset class="fld"><legend>Have you had any of these?</legend>{_grid(intake_spec.DIAGNOSES)}</fieldset>
{_t("in-dental-other", "Other dental problems, injuries, or treatment", hint="with the approximate year")}
</div>
<div class="form-section">
<h3>Allergies</h3>
<fieldset class="fld"><legend>Are you allergic to, or have you had a bad reaction to, any of these?</legend>{_grid(intake_spec.ALLERGIES)}</fieldset>
{_t("in-allergy-other", "Other allergies, and what happened")}
</div>
<div class="form-section">
<h3>Your mouth day to day</h3>
<p class="sub-note">In the past month, how often do you notice each of these? 1 means never, 5 means always.</p>
{comfort}
</div>
<div class="form-section">
<h3>Signature</h3>
<p class="sub-note">The answers on this form are true and complete to the best of my knowledge. I will tell the office if my health, medicines, or insurance change.</p>
<div class="cols-2">{_t("in-sign", "Type your full name as your signature", autocomplete="name")}{_t("in-sign-date", "Date", "date")}</div>
<div class="fld"><label class="check"><input id="ack" type="checkbox" name="ack"><span>I have read the <a href="{href(current, "privacy", "notice-of-privacy-practices")}">Notice of privacy practices</a>.</span></label></div>
<button class="button" type="submit" id="intake-submit">Submit demo form</button>
<p class="err" id="intake-err" role="alert"></p>
<div class="done" id="intake-done" hidden tabindex="-1"><h3>Demo only</h3>
<p><strong>In a live site this goes securely to the office.</strong> Here, nothing was sent or saved, and the fields were cleared.</p></div>
</div>
</form>"""


def history_body(current: str) -> str:
    return page_h(
        current,
        "new-patient-forms",
        "New patient forms",
        "Fill out your intake form before your first visit, so the visit can start on time.",
    ) + f"""<section class="section"><div class="container">
{split_head("Before your first visit", "choose-an-option", "Two ways to fill it out", "Either one works. Pick whichever is easier for you. The office gets the same questions both ways.")}
<div class="intake-opts">
<div class="opt-card"><p class="kicker">Option 1</p><h3>Fill out online</h3>
<p>Answer on your phone or computer. It takes about ten minutes and works on any screen size.</p>
<a class="button" href="#fill-out-online">Fill out online</a></div>
<div class="opt-card"><p class="kicker">Option 2</p><h3>Download PDF form</h3>
<p>Fill on your computer, or print and bring it. Three pages, Letter size, ready to type in.</p>
<a class="button button--ghost" href="forms/new-patient-intake-form.pdf" download="Sorrel-Bridge-new-patient-intake-form.pdf">Download PDF form</a></div>
</div>
<p class="fine-print">Prefer to do it at the office? Come ten minutes early and the front desk will hand you a clipboard.</p>
</div></section>
<section class="section section--tint"><div class="container grid12">
<div class="span-8">
<div class="form-head" id="fill-out-online"><p class="kicker">Option 1</p><h2>Fill out online</h2></div>
<p class="demo-note"><b>Demo only. Nothing you type is sent or saved.</b> In a live site this form goes securely to the office. You can try it out with made-up answers.</p>
{intake_form(current)}
<p class="fine-print">Small print: the live online version of this form runs on a HIPAA-compliant form service, under a signed business associate agreement, and links to the practice's Notice of privacy practices. This demo has no service behind it.</p>
</div>
<aside class="start-9 sticky-aside">
<div class="side-card"><h3>Prefer paper?</h3><p>The <a href="forms/new-patient-intake-form.pdf" download="Sorrel-Bridge-new-patient-intake-form.pdf">PDF form</a> asks the same questions. Fill it on your computer, or print it and bring it in.</p></div>
<div class="side-card"><h3>Bring with you</h3><ul><li>Photo ID</li><li>Dental insurance card</li><li>A list of your medicines</li><li>Your previous dentist's name, so recent X-rays can be sent over</li></ul></div>
<div class="side-card warn"><p><strong>Trouble breathing or serious swelling? Call <a href="tel:911">911</a>.</strong> For a knocked-out tooth or swelling with a fever, call the office at <a href="tel:{TEL}">{PHONE}</a>. Don't use a form.</p></div>
</aside>
</div></section>"""


def privacy_body(current: str) -> str:
    return page_h(
        current,
        "notice-of-privacy-practices",
        "Notice of privacy practices",
        f"How {NAME} may use and share health information about you, and your rights.",
    ) + f''' <section class="section"><div class="container">
<div class="prose">
<p>Effective December 4, 2026.</p>
<p class="npp-required">THIS NOTICE DESCRIBES HOW MEDICAL INFORMATION ABOUT YOU MAY BE USED AND DISCLOSED AND HOW YOU CAN GET ACCESS TO THIS INFORMATION. PLEASE REVIEW IT CAREFULLY.</p>
<h2>Uses without a separate authorization</h2>
<p><b>Treatment.</b> The dentist may share X-rays and findings with another clinician who is treating you, for example the oral surgeon who will remove a wisdom tooth or place an implant.</p>
<p><b>Payment.</b> The office may send the X-rays and treatment codes that support a claim to the dental plan that is paying for the visit.</p>
<p><b>Health care operations.</b> The office may use a chart in a quality review of whether cleaning reminders went out on schedule.</p>
<p>Other uses and disclosures permitted or required by the Privacy Rule, such as certain public-health reports or disclosures required by law, can be made without an authorization. Uses that need an authorization under 45 CFR 164.508, including most marketing and the sale of protected health information, are not done unless you sign an authorization. You may revoke that authorization in writing, except where the office has already acted on it.</p>
<p>The office does not use health information for fundraising, is not a health plan, and does not create or receive substance-use-disorder records covered by 42 CFR Part 2.</p>
<p>Information that is disclosed as the Privacy Rule allows may be redisclosed by the recipient and, in that recipient's hands, may no longer be protected by the same rule.</p>
<h2>Your rights</h2>
<ul>
<li>Ask the office to restrict some uses and disclosures. The office does not have to agree, except where 45 CFR 164.522(a)(1)(vi) says it must.</li>
<li>Ask for confidential communications, for example a call at a number that is not the home phone.</li>
<li>Look at and get a copy of the record the office keeps, including X-rays.</li>
<li>Ask to amend a record you believe is wrong.</li>
<li>Ask for an accounting of certain disclosures.</li>
<li>Get a paper copy of the notice, even if you saw it on a screen.</li>
</ul>
<h2>The office's duties</h2>
<p>A covered entity is required by law to maintain the privacy of protected health information, to give this kind of notice of its legal duties and privacy practices, and to notify affected people after a breach of unsecured protected health information. It must abide by the notice currently in effect. It may change the notice and make the new terms apply to information it already has. When it does, the revised notice is available on request and posted here on a real site.</p>
<h2>Complaints</h2>
<p>You may complain to the privacy officer below, and to the U.S. Department of Health and Human Services, if you believe your privacy rights were violated. The office will not retaliate for a complaint. The public filing page is <a href="https://www.hhs.gov/hipaa/filing-a-complaint/index.html">How to file a health information privacy or security complaint</a>.</p>
<h2>Contact</h2>
<p>Privacy officer, {NAME}, {ADDR}, {CITY}, {PHONE}.</p>
</div>
</div></section>'''


def accessibility_body(current: str) -> str:
    return page_h(
        current,
        "accessibility",
        "Accessibility",
        "How the site is built to work for everyone, and who to call if something gets in the way.",
    ) + f'''<section class="section"><div class="container"><div class="prose">
<p>Every page has a skip link, one main region, visible focus outlines, and labels on every form field. White text on the photo at the top of the home page sits on a dark teal shade so it stays readable. Moving parts slow down or stop when your device asks for less motion.</p>
<p>Photos have written descriptions.</p>
<p>This site has not had a full WCAG audit, so it doesn't claim a conformance level. If something gets in your way, call {PHONE}.</p>
<p><a href="{href(current, "contact", "contact")}">Contact</a></p>
</div></div></section>'''


def not_found() -> str:
    return layout(
        "missing",
        f"Page not found | {NAME}",
        "There is no page at that address.",
        page_h("missing", "page-not-found", "Page not found", "That page could not be found.")
        + f'<section class="section"><div class="container"><p><a href="index.html">{NAME}</a></p></div></section>',
    )


def write_site_index(pages: dict) -> None:
    """One entry per heading with an id: heading text, link, and the text under it.
    The chat uses this to point people at the page that mentions a word."""
    import html as H
    entries = []
    for name, page in pages.items():
        fn = "index.html" if name == "index" else f"{name}.html"
        m = re.search(r"<main[^>]*>(.*)</main>", page, re.S)
        body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", m.group(1), flags=re.S)
        found = []
        for m in re.finditer(
            r'<h([12])[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\1>'
            r'|<div class="(?:split-head|form-head|faq-head)"[^>]*\bid="([^"]+)"[^>]*>.*?<h([12])[^>]*>(.*?)</h\5>',
            body,
            re.S,
        ):
            if m.group(2):
                found.append((m.start(), m.end(), m.group(2), m.group(3)))
            else:
                found.append((m.start(), m.end(), m.group(4), m.group(6)))
        for i, (start, end, hid, title) in enumerate(found):
            stop = found[i + 1][0] if i + 1 < len(found) else len(body)
            text = re.sub(r"<[^>]+>", " ", body[end:stop])
            alts = " ".join(re.findall(r'alt="([^"]+)"', body[end:stop]))
            text = H.unescape(re.sub(r"\s+", " ", text + " " + alts)).strip().lower()
            entries.append({"h": H.unescape(re.sub(r"<[^>]+>", "", title)).strip(), "u": f"{fn}#{hid}", "t": text})
    (ROOT / "site-index.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
    print("site-index.json", len(entries))


def main() -> None:
    def L(name, title, desc, body, extra=""):
        return layout(name, f"{title} | {NAME}", desc, body, extra)
    pages = {
        "index": layout(
            "index",
            f"{NAME} | Cleanings, fillings, crowns, and emergency visits (demo)",
            f"A demo site for {NAME}, a fictional family dental practice: cleanings, fillings, crowns, implants, whitening, clear aligners, kids' visits, and emergency care.",
            index_body(),
            extra_head=f'<meta property="og:title" content="{NAME}">\n'
            '<meta property="og:description" content="Demo site for a fictional family dental practice by Martial Web Studios.">\n'
            f'<meta property="og:image" content="{ORIGIN}/img/hero-960.webp">\n'
            '<meta property="og:type" content="website">\n'
            + local_business_ld(),
        ),
        "services": L("services", "Services", "Cleanings and exams, emergency dental care, fillings, crowns, implants, whitening, clear aligners, and kids' dentistry.", services_body("services")),
        "gallery": L("gallery", "Gallery", "Real photos of dental treatment rooms, with credits.", gallery_body("gallery")),
        "team": L("team", "Our team", f"The dentists, hygienist, and front desk at {NAME}.", team_body("team")),
        "insurance": L("insurance", "Insurance", f"Dental insurance, the membership plan, and financing at {NAME}.", insurance_body("insurance")),
        "reviews": L("reviews", "Reviews", "Sample reviews for a fictional practice. Not from real patients.", reviews_body("reviews")),
        "blog": L("blog", "Blog", f"Dental notes from {NAME}.", blog_body("blog")),
        "cleaning-visit": L(
            "cleaning-visit", "What happens at a cleaning and exam", "What a dental cleaning and exam includes.",
            post("cleaning-visit", "what-happens-at-a-cleaning-and-exam", "What happens at a cleaning and exam", "9 November 2026", [
                "A cleaning and an exam are two different jobs done in the same visit. The hygienist does the cleaning. The dentist does the exam. Knowing which is which makes the hour easier to follow.",
                "The hygienist starts by asking what has changed since your last visit: new medicines, a tooth that has been bothering you, a new retainer. Then comes the cleaning itself. Hardened buildup, called tartar, sticks to teeth where a brush can't reach it, and only an instrument takes it off. Polishing and flossing finish it.",
                "Your gums are measured with a small ruler that checks the depth of the space between each tooth and the gum. Numbers that creep up over the years tell the dentist more than any single visit does.",
                "X-rays are not taken every time. Small bitewing X-rays, which show the spaces between back teeth, are often taken about once a year. A full set is taken every few years, or sooner if something needs a closer look.",
                "The dentist then checks each tooth, your bite, old fillings and crowns, and the soft tissue of your mouth, including the tongue and cheeks. You should leave knowing three things: whether anything needs treatment, what it would cost with your plan, and when to come back.",
            ]),
        ),
        "kids-first-visit": L(
            "kids-first-visit", "Your child's first dental visit", "What happens at a child's first dental visit.",
            post("kids-first-visit", "your-childs-first-dental-visit", "Your child's first dental visit", "14 August 2026", [
                "The first visit is usually around the first birthday or when the first tooth comes in, whichever is first. It is short. Most of it is about letting your child get used to the room, the light, and the chair.",
                "Many toddlers sit on a parent's lap, knee to knee with the dentist. The dentist counts the teeth, looks at how they are coming in, and checks the gums. There may be a quick brush and a coat of fluoride varnish if the dentist recommends it.",
                "Bring any questions about teething, thumb sucking, pacifiers, or bottles. Those conversations are part of the visit, and there are no wrong questions.",
                "At home, talk about the visit in plain words. Skip phrases like \"it won't hurt\", which plant the idea that it might. \"The dentist will count your teeth\" is enough. Reading a picture book about a dental visit the week before helps some kids.",
                "After the first visit, most children come back every six months, the same as adults. The visits get longer as they get older and more teeth come in.",
            ]),
        ),
        "aligner-questions": L(
            "aligner-questions", "Clear aligners: questions to ask first", "Questions to ask before starting clear aligner treatment.",
            post("aligner-questions", "clear-aligners-questions-to-ask-first", "Clear aligners: questions to ask first", "2 April 2026", [
                "Clear aligners are removable plastic trays that move teeth a little at a time. They work well for many adults and teens. They are not the right tool for every bite, so a few questions up front save time later.",
                "<b>Is my case a good fit for aligners?</b> Crowding and gaps often are. Large bite problems, where the upper and lower jaws don't line up, may need an orthodontist and sometimes braces.",
                "<b>How many hours a day do I wear them?</b> Most plans call for wearing them most of the day and night, taking them out only to eat and brush. Treatment only moves as fast as the trays are worn.",
                "<b>What is included in the price?</b> Ask whether the quote includes refinement trays if teeth don't track, the check-in visits, and the retainer at the end.",
                "<b>What happens after?</b> Teeth tend to drift back without a retainer. Ask what kind of retainer you'll get, how long to wear it each night, and what a replacement costs.",
            ]),
        ),
        "contact": L("contact", "Contact", f"Phone, email, hours, and directions for {NAME}.", contact_body("contact")),
        "appointment": L("appointment", "Request an appointment", f"Request a routine visit at {NAME}.", appointment_body("appointment")),
        "health-history": L("health-history", "New patient forms", f"Fill out the {NAME} new-patient intake form online, or download the fillable PDF.", history_body("health-history")),
        "privacy": L("privacy", "Notice of privacy practices", f"Notice of privacy practices for {NAME}.", privacy_body("privacy")),
        "faq": L("faq", "FAQ", f"Answers to common questions about cleanings, emergencies, kids, X-rays, nerves, and insurance at {NAME}.", faq_body("faq")),
        "accessibility": L("accessibility", "Accessibility", f"Accessibility notes for the {NAME} website.", accessibility_body("accessibility")),
    }
    for name, html in pages.items():
        filename = "index.html" if name == "index" else f"{name}.html"
        (ROOT / filename).write_text(html, encoding="utf-8")
        print(filename, len(html))
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "sitemap.xml").unlink(missing_ok=True)
    (ROOT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (ROOT / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow, noarchive\n  Referrer-Policy: no-referrer\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    write_site_index(pages)


if __name__ == "__main__":
    main()
