#!/usr/bin/env python3
"""Generates every static HTML page for Maria Aziz's portfolio from shared
head/sidebar/footer templates plus per-page content blocks in pages.py.
Re-run pages.py any time a page's content or the shared chrome changes."""

import os

SITE_URL = "https://www.imadi.tech"  # Canonical production host; redirect the apex domain to www.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV_ITEMS = [
    ("Home", "/"),
    ("Services", "/services/"),
    ("WhatsApp Automation", "/whatsapp-automation/"),
    ("About", "/about/"),
    ("Work", "/work/"),
    ("Demos", "/media/"),
    ("FAQ", "/faq/"),
    ("Contact", "/contact/"),
]

ORG_ID = SITE_URL + "/#organization"
PERSON_ID = SITE_URL + "/#maria-aziz"
WEBSITE_ID = SITE_URL + "/#website"

# Shared structured data on every page: who IMADI Tech is, who Maria Aziz is,
# and the website they publish. Only facts that are already stated on the site.
SITE_GRAPH = [
    {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": "IMADI Tech",
        "legalName": "IMADI Tech",
        "alternateName": ["IMADI Tech by Maria Aziz", "imadi.tech"],
        # An unnamed denial ("any other business with a similar name") is not
        # something a search or answer engine can act on, and Google's AI
        # Overview duly merged all three names anyway. Naming the two entities
        # here is precise and machine-readable; the visible pages carry the
        # same statement once, on /about/ and /faq/, rather than on every page.
        "disambiguatingDescription": ("IMADI Tech is the automation studio founded and run by Maria Aziz in Karachi, "
                                      "at www.imadi.tech. It is a separate company from Imadi Technologies and from "
                                      "Imadi Innovations, has no shared ownership or staff with either, and is not "
                                      "responsible for their products or websites."),
        "url": SITE_URL + "/",
        "logo": SITE_URL + "/assets/favicon-imadi.png",
        "email": "maria@imadi.tech",
        "telephone": "+92 315 3205484",
        "foundingDate": "2026-05",
        "founder": {"@id": PERSON_ID},
        "description": ("IMADI Tech is an AI automation company in Karachi, Pakistan, founded by Maria Aziz. "
                        "It builds WhatsApp chatbots and lead automation, custom ERP and business management "
                        "systems, and SaaS products for small and mid-sized businesses."),
        "address": {"@type": "PostalAddress", "addressLocality": "Karachi", "addressRegion": "Sindh", "addressCountry": "PK"},
        "areaServed": ["Pakistan", "United Arab Emirates", "United Kingdom", "Canada", "Kenya", "United States"],
        "knowsAbout": ["WhatsApp chatbots", "WhatsApp Business API", "Lead follow-up automation",
                       "Business process automation", "ERP systems", "SaaS development", "AI chatbots"],
        "sameAs": ["https://www.facebook.com/profile.php?id=61595887345917",
                   "https://www.instagram.com/imadi.tech/",
                   "https://www.linkedin.com/company/145306089/",
                   "https://clutch.co/profile/imadi-tech",
                   "https://www.google.com/maps/place/?q=place_id:ChIJXyJV-OHj9QYRI-mL8w4e1kk"],
    },
    {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "Maria Aziz",
        "jobTitle": "Founder & AI Specialist",
        "worksFor": {"@id": ORG_ID},
        "url": SITE_URL + "/about/",
        "image": SITE_URL + "/assets/maria-aziz.jpg?v=3",
        "email": "maria@imadi.tech",
        "description": ("Maria Aziz is the founder of IMADI Tech, an AI automation company in Karachi, Pakistan. "
                        "She builds WhatsApp chatbots and lead automation, custom ERP and business management "
                        "systems, and SaaS products, designing the architecture and writing the software herself. "
                        "Her client platforms are live and in daily use in Pakistan, the United Kingdom and Kenya, "
                        "and she has delivered client websites in Canada and the United States."),
        "homeLocation": {"@type": "Place", "name": "Karachi, Pakistan"},
        "workLocation": {"@type": "Place", "name": "Karachi, Sindh, Pakistan"},
        "knowsLanguage": ["en", "ur"],
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "University of Karachi",
             "url": "https://www.uok.edu.pk/"},
            {"@type": "CollegeOrUniversity", "name": "Institute of Business Administration (IBA), Karachi",
             "url": "https://www.iba.edu.pk/"},
        ],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential",
             "name": "Specialisation Certificate: Artificial Intelligence / Machine Learning / Deep Learning",
             "credentialCategory": "certificate",
             "educationalLevel": "Professional specialisation",
             "about": "Machine learning, deep learning and NLP pipelines with scikit-learn, TensorFlow, PyTorch and Keras",
             "recognizedBy": {"@type": "CollegeOrUniversity",
                              "name": "Institute of Business Administration (IBA), Karachi"},
             "dateCreated": "2026-05"},
            {"@type": "EducationalOccupationalCredential",
             "name": "Bachelor of Public Administration (BSPA)",
             "credentialCategory": "degree",
             "recognizedBy": {"@type": "CollegeOrUniversity", "name": "University of Karachi"},
             "dateCreated": "2025-12"},
            {"@type": "EducationalOccupationalCredential",
             "name": "Bachelor of Arts (Psychology)",
             "credentialCategory": "degree",
             "recognizedBy": {"@type": "CollegeOrUniversity", "name": "University of Karachi"},
             "dateCreated": "2011-12"},
        ],
        "knowsAbout": ["AI automation", "WhatsApp chatbots", "Conversational AI", "Large language models",
                       "Natural language processing", "Machine learning", "Sentiment analysis",
                       "ERP and accounting systems", "SaaS development", "Python", "FastAPI", "Flask",
                       "PostgreSQL", "React", "TypeScript", "Firebase", "Meta WhatsApp Cloud API"],
        "sameAs": ["https://www.linkedin.com/in/maria-aziz-ai/", "https://github.com/Mariyah52"],
    },
    {
        "@type": "WebSite",
        "@id": WEBSITE_ID,
        "url": SITE_URL + "/",
        "name": "IMADI Tech",
        "publisher": {"@id": ORG_ID},
        "inLanguage": "en",
    },
]


def ld_script(nodes):
    import json
    data = {"@context": "https://schema.org", "@graph": nodes}
    body = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'    <script type="application/ld+json">\n{body}\n    </script>\n'


SIDE_NAME = "Maria Aziz"
SIDE_TITLE = "AI Product Founder & Technology Entrepreneur"
SIDE_PITCH = ("Building AI-powered products, intelligent automation, conversational "
              "systems and scalable SaaS solutions for real-world problems.")

ICON_LINKEDIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45z"/></svg>'
ICON_GITHUB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.1.79-.25.79-.56v-2c-3.2.7-3.87-1.37-3.87-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.18 1.76 1.18 1.02 1.75 2.68 1.25 3.34.95.1-.74.4-1.25.72-1.54-2.55-.29-5.23-1.28-5.23-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.04 0 0 .96-.31 3.15 1.18a10.9 10.9 0 0 1 5.74 0c2.19-1.49 3.15-1.18 3.15-1.18.62 1.58.23 2.75.11 3.04.74.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.38-5.25 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>'
WA_LINK = 'https://wa.me/923421393991?text=Hi%20Marist!'
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true" width="20" height="20"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35M12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.31l-.34-.2-3.57.94.95-3.48-.22-.36A9.4 9.4 0 0 1 2.6 12C2.6 6.8 6.84 2.56 12.06 2.56c2.52 0 4.9.99 6.68 2.77A9.38 9.38 0 0 1 21.5 12c0 5.2-4.24 9.44-9.45 9.44M20.1 3.9A11.3 11.3 0 0 0 12.05.6C5.78.6.67 5.71.67 12c0 2 .52 3.97 1.52 5.7L.57 23.4l5.83-1.53A11.4 11.4 0 0 0 12.04 23.4h.01c6.27 0 11.38-5.11 11.38-11.4 0-3.04-1.18-5.9-3.33-8.1"/></svg>'
ICON_THEME = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'


def related(*links):
    """An in-content block of links to other pages on the site.

    Every page needs a few links inside its own content, not only in the
    header and footer: that is how a crawler reaches the rest of the site
    from wherever it lands, and how it works out which pages belong
    together. Pass (href, anchor text) pairs; the anchor text should say
    what is on the other page, not "click here"."""
    items = " · ".join(f'<a href="{h}">{t}</a>' for h, t in links)
    return f"""
        <section class="wrap section reveal">
            <div class="card">
                <h2 style="font-size:1.05rem;margin:0 0 8px;">Keep reading</h2>
                <p style="margin:0;">{items}</p>
            </div>
        </section>
"""


def nav_html(current_path):
    links = []
    for label, href in NAV_ITEMS:
        current = ' aria-current="page"' if href == current_path else ''
        links.append(f'<a href="{href}"{current}>{label}</a>')
    return "\n                    ".join(links)


def head(title, description, path, extra="", ld=None, image="/assets/maria-aziz.jpg?v=3"):
    return f"""<!doctype html>
<html lang="en" data-theme="light">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{SITE_URL}{path}">
    <link rel="canonical" href="{SITE_URL}{path}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:site_name" content="IMADI Tech">
    <meta property="og:locale" content="en_PK">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{SITE_URL}{image}">
    <meta name="author" content="Maria Aziz">
    <!-- Google tag (Analytics: IMADI Tech / imadi.tech). Queued immediately,
         fetched once the page has painted and the browser is idle, so the tag
         never sits between the visitor and the first paint. -->
    <script>window.dataLayer = window.dataLayer || [];function gtag(){{dataLayer.push(arguments);}}gtag('js', new Date());
    (function(){{var done=false;function load(){{if(done)return;done=true;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=GTM-KM4TM5SP';document.head.appendChild(s);}}
    function schedule(){{if(window.requestIdleCallback){{requestIdleCallback(load,{{timeout:2000}});}}else{{setTimeout(load,800);}}}}
    if(document.readyState==='complete'){{schedule();}}else{{window.addEventListener('load',schedule);}}
    ['pointerdown','keydown','touchstart'].forEach(function(ev){{window.addEventListener(ev,load,{{once:true,passive:true}});}});}})();</script>
    <meta name="geo.region" content="PK-SD">
    <meta name="geo.placename" content="Karachi">
    <link rel="icon" href="/assets/favicon-imadi.png" type="image/png">
    <link rel="preload" href="/assets/inter-var.woff2" as="font" type="font/woff2" crossorigin>
    <style>@font-face{{font-family:Inter;src:url(/assets/inter-var.woff2) format('woff2');font-weight:100 900;font-style:normal;font-display:swap;}}</style>
    <meta property="og:image" content="{SITE_URL}{image}">
    <script>try{{var t=localStorage.getItem('theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}</script>
    <link rel="stylesheet" href="/assets/site.css">
{ld_script(SITE_GRAPH + (ld or []))}{extra}</head>
"""


def page(title, description, path, body, extra_head="", extra_scripts="", ld=None, image="/assets/maria-aziz.jpg?v=3"):
    return head(title, description, path, extra_head, ld, image) + f"""
<body{' class="home"' if path == "/" else ''}>
    <div class="spotlight" id="spotlight" aria-hidden="true"></div>
    <a class="skip" href="#main">Skip to content</a>

    <div class="shell">
        <header class="side">
            <div class="side-top">
                <a class="side-id" href="/">
                    <img class="side-photo" src="/assets/maria-aziz-264.webp" alt="Maria Aziz, founder of IMADI Tech, Karachi" width="88" height="88" decoding="async">
                    <span class="side-name">{SIDE_NAME}</span>
                </a>
                <div class="brand" aria-label="Founder, IMADI Tech">
                    <img src="/assets/imadi-mark-90.webp" alt="IMADI Tech logo" width="30" height="26" decoding="async">
                    <span class="brand-text"><span class="brand-name">IMADI<span>TECH</span></span><span class="brand-role">Founder</span></span>
                </div>
                <p class="side-title">{SIDE_TITLE}</p>
                <p class="side-pitch">{SIDE_PITCH}</p>
                <nav class="side-nav" aria-label="Main">
                    {nav_html(path)}
                </nav>
            </div>
            <div class="side-bottom">
                <ul class="social">
                    <li><a href="https://www.linkedin.com/in/maria-aziz-ai/" target="_blank" rel="noopener" aria-label="LinkedIn">{ICON_LINKEDIN}</a></li>
                    <li><a href="https://github.com/Mariyah52" target="_blank" rel="noopener" aria-label="GitHub">{ICON_GITHUB}</a></li>
                    <li><a href="mailto:maria@imadi.tech" aria-label="Email">{ICON_MAIL}</a></li>
                    <li><button type="button" id="themeToggle" aria-label="Switch between light and dark">{ICON_THEME}</button></li>
                </ul>
            </div>
        </header>

        <div class="content">
            <main id="main">
{body}
            </main>

            <footer class="foot">
                <span>© <span id="year"></span> IMADI Tech · Maria Aziz · Karachi, Pakistan</span>
                <span class="foot-links"><a href="/services/">Services</a> · <a href="/whatsapp-automation/">WhatsApp automation</a> · <a href="/what-is-whatsapp-automation/">What it is</a> · <a href="/work/">Work</a> · <a href="/faq/">FAQ</a> · <a href="/blog/">Blog</a> · <a href="/sell-by-chat-playbook/">Playbook</a> · <a href="/whatsapp-chatbot-developer-pakistan/">Developer</a> · <a href="/ai-automation-for-business/">ERP &amp; custom software</a> · <a href="/whatsapp-automation-results/">Results</a> · <a href="/about/">About</a> · <a href="/press/">Press</a> · <a href="/contact/">Contact</a> · <a href="mailto:maria@imadi.tech">maria@imadi.tech</a> · WhatsApp <a href="https://wa.me/923153205484" target="_blank" rel="noopener">0315 3205484</a></span>
                <span class="foot-brand"><img src="/assets/imadi-mark-90.webp" alt="" width="18" height="16" loading="lazy" decoding="async"> Founder, IMADI Tech</span>
            </footer>
        </div>
    </div>
    <a class="wa-fab" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Say hi to Marist, my AI assistant, on WhatsApp">{ICON_WA}<span class="wa-fab-text"><strong>Say hi to Marist</strong><small>AI assistant · WhatsApp</small></span></a>
    <script defer src="/assets/site.js"></script>
    <script defer src="/assets/marist-chat.js"></script>
{extra_scripts}</body>

</html>
"""


CHANGED = set()  # paths whose content this build actually altered


# These pages were edited directly in HTML after they were generated, so the
# live file is newer than its template. The build must not overwrite them:
# edit the HTML itself, or move the change into the template and remove the
# path from this list.
HAND_EDITED = {
    "/about/index.html",
    "/ai-automation-for-business/index.html",
    "/blog/index.html",
    "/blog/why-businesses-lose-whatsapp-leads/index.html",
    "/case-study/ai-commerce-engine/index.html",
    "/case-study/company-monitor/index.html",
    "/case-study/uk-logistics-erp/index.html",
    "/case-study/uk-logistics-whatsapp/index.html",
    "/contact/index.html",
    "/index.html",
    "/services/index.html",
    "/whatsapp-automation/dubai-uae/index.html",
    "/whatsapp-automation/united-kingdom/index.html",
}


def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    if "/" + path.lstrip("/") in HAND_EDITED and os.path.exists(full):
        print("kept (hand edited)", path)
        return False
    os.makedirs(os.path.dirname(full), exist_ok=True)
    # Leave an unchanged file alone. Its modification date is what tells the
    # sitemap when the page really last changed, and rewriting identical
    # bytes every build would reset that and make <lastmod> meaningless.
    if os.path.exists(full):
        with open(full, encoding="utf-8") as f:
            if f.read() == content:
                print("unchanged", path)
                return False
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    CHANGED.add(path if path.endswith("/") else path.replace("index.html", ""))
    print("wrote", path)
    return True


def lastmod(path):
    """The date this page's content last changed, as YYYY-MM-DD.

    Changed in this build means today. Otherwise ask git when the file was
    last committed, so <lastmod> reflects the page and not the build run."""
    import datetime
    import subprocess
    today = datetime.date.today().isoformat()
    if path in CHANGED:
        return today
    rel = (path.lstrip("/") + "index.html") if path.endswith("/") else path.lstrip("/")
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel],
                             cwd=ROOT, capture_output=True, text=True,
                             check=True).stdout.strip()
        return out or today
    except Exception:
        return today
