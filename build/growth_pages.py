#!/usr/bin/env python3
"""Industry landing pages and the blog for imadi.tech, built by pages.py.

Each industry page targets the searches a business owner in that industry makes
("WhatsApp chatbot for furniture business"), with its own FAQ and structured data.
Facts follow the same rule as the rest of the site: only what IMADI Tech has
actually built or can stand behind. No invented statistics or prices.
"""
import html

from generate import page, write, SITE_URL, ORG_ID, PERSON_ID, WEBSITE_ID
from seo_pages import WA_MARIA, breadcrumb

e = html.escape

INDUSTRIES = [
    {
        "slug": "furniture",
        "nav": "Furniture & interiors",
        "title": "WhatsApp Chatbot for Furniture & Interiors | IMADI Tech",
        "description": "WhatsApp automation for furniture showrooms and interior firms in Karachi: instant replies with designs and prices, PDF quotes and automatic follow-ups.",
        "eyebrow": "WhatsApp automation · Furniture & interiors",
        "h1": "A WhatsApp assistant for furniture and interior businesses",
        "intro": ("Furniture buyers message several showrooms at once, usually in the evening, asking for photos, sizes and prices. "
                  "IMADI Tech sets up an AI assistant on your WhatsApp Business number that answers them instantly with your designs and price ranges, "
                  "asks for room size and city, sends a quotation, and follows up if they go quiet."),
        "problems": [
            ("Price questions at night", "Most \"price?\" and \"do you have this in walnut?\" messages arrive after the showroom closes and wait until the next day."),
            ("Quotes that go quiet", "Custom sofas, beds and wardrobes need a quote, and many buyers disappear after receiving one without a follow-up."),
            ("Leads on salespeople's phones", "When each salesperson handles their own chats, the owner can't see which leads were answered, quoted or lost."),
        ],
        "features": [
            "Shares your catalog photos and price ranges for sofas, beds, dining sets and wardrobes",
            "Asks the questions your team needs: product, size, fabric or wood, city and budget",
            "Sends a PDF quotation on WhatsApp with your logo",
            "Follows up the next day, and again a few days later, with buyers who stopped replying",
            "Hands serious buyers to your salesperson with the full chat attached",
            "Shows every lead, its status and its salesperson in one dashboard",
        ],
        "chat": [("in", "Hi, what's the price of this L-shaped sofa? 👇"),
                 ("out", "Hello! It starts from the range on our price list. Which size do you need: 5, 6 or 7 seater?"),
                 ("in", "7 seater, in grey"),
                 ("out", "Great choice. Which city should we deliver to? I'll send your quotation right away.")],
        "proof": [("alico", "One business app for quotations, invoices, stock and payments."),
                  ("company-monitor", "For a multi-branch business in Nairobi, Kenya: see every WhatsApp lead and conversation across branches and salespeople.")],
        "faq": [
            ("Can the assistant show my furniture designs?", "Yes. It shares photos and price ranges from a catalog and price sheet that you update yourself, so new designs and price changes go live without calling a developer."),
            ("Can it handle custom sizes and fabrics?", "Yes. It collects the size, fabric or wood, color and city, then either sends a quotation from your price list or hands the chat to your team for a custom quote."),
            ("Will my salespeople still talk to customers?", "Yes. The assistant handles first replies and common questions, then passes buyers who are ready to your salespeople, with the full conversation attached."),
        ],
    },
    {
        "slug": "kitchens-wardrobes",
        "nav": "Kitchens & wardrobes",
        "title": "WhatsApp Chatbot for Kitchen & Wardrobe Firms | IMADI Tech",
        "description": "WhatsApp automation for kitchen, cabinet and wardrobe makers: collect measurements and photos, book site visits, send quotations and follow up automatically.",
        "eyebrow": "WhatsApp automation · Kitchens & wardrobes",
        "h1": "A WhatsApp assistant for kitchen and wardrobe companies",
        "intro": ("Kitchen and wardrobe projects start with questions about layouts, materials and measurements, and end with a quotation. "
                  "IMADI Tech's WhatsApp assistant collects those details and photos from the customer, books site visits, sends quotes, "
                  "and keeps following up, so your team spends its time measuring and building."),
        "problems": [
            ("The gap after measurement", "Customers wait days between the site visit and the estimate, and some sign with someone else in that time."),
            ("Scattered photos and sizes", "Kitchen photos, wall sizes and preferences arrive across several chats and are hard to find later."),
            ("Overseas clients in other time zones", "Pakistanis abroad furnishing a home here message while your team is asleep."),
        ],
        "features": [
            "Asks for kitchen layout (L-shape, U-shape, straight), wall sizes and photos",
            "Shares material and finish options with price ranges",
            "Books a site visit and confirms it on WhatsApp",
            "Sends the quotation as a PDF and reminds the customer before it expires",
            "Answers overseas clients instantly, at any hour",
            "Keeps every project's photos, sizes and messages together in one dashboard",
        ],
        "chat": [("in", "I want a new kitchen in my DHA flat. Can you send a quote?"),
                 ("out", "Of course! What layout is it: L-shape, U-shape or straight? Please share a photo and the wall lengths."),
                 ("in", "L-shape, 10 ft and 7 ft. Photo attached 📷"),
                 ("out", "Thank you! Would Saturday or Monday suit you for a free site visit?")],
        "proof": [("alico", "Quotations, challans and invoices generated in one app and shared on WhatsApp."),
                  ("renaz", "Customers book, share location and pick a time slot entirely on WhatsApp.")],
        "faq": [
            ("Can the assistant book site visits?", "Yes. It offers available days, confirms the visit on WhatsApp and adds it to your team's list, so nobody has to coordinate by phone."),
            ("Can it send quotations?", "Yes. It can send a quotation as a PDF from your price list, or hand the chat to your team when a project needs a custom estimate."),
            ("Does it work for overseas clients?", "Yes. It replies instantly at any hour, which helps with clients in the UAE, the UK and elsewhere who message while your team is offline."),
        ],
    },
    {
        "slug": "logistics",
        "nav": "Logistics & delivery",
        "title": "WhatsApp Bot for Logistics & Courier Companies | IMADI Tech",
        "description": "WhatsApp bots for logistics companies: rate questions, order inquiries, damage claims with photos and documents, and a dashboard to approve or reject them.",
        "eyebrow": "WhatsApp automation · Logistics",
        "h1": "WhatsApp bots for logistics and delivery companies",
        "intro": ("Logistics teams answer the same questions all day: rates, order status, and what to do when something arrives damaged. "
                  "IMADI Tech builds WhatsApp bots that handle those conversations step by step, collect the right details and documents, "
                  "and send everything to a dashboard where your team takes action."),
        "problems": [
            ("Claims buried in email", "Damage claims arrive as long email threads with photos and invoices scattered across messages."),
            ("Repeated rate questions", "Staff spend hours answering the same rate and coverage questions from customers."),
            ("No single view", "Without one dashboard, it's hard to see which claims or inquiries are open, approved or rejected."),
        ],
        "features": [
            "Guided claim filing on WhatsApp: claim type, shipment details, photos and invoice PDF",
            "Rate and coverage answers from a rate card you maintain",
            "Order and shipment inquiries routed to the right team",
            "A dashboard to review, raise, approve or reject each claim",
            "Customers kept updated on WhatsApp at every step",
        ],
        "chat": [("in", "NEW"),
                 ("out", "Hello! What would you like to report? 1. Damaged goods 2. Lost parcel"),
                 ("in", "1"),
                 ("out", "Sorry to hear that. Please send the tracking number, then photos of the label and the damage.")],
        "proof": [("uk-logistics-whatsapp", "A WhatsApp bot that runs a UK logistics company's damage-claims process."),
                  ("uk-logistics-erp", "A custom ERP and accounting platform with UK VAT and credit notes.")],
        "faq": [
            ("Can customers file claims on WhatsApp?", "Yes. The bot asks for the claim type, shipment details, labeled photos and the invoice, then submits a complete claim to your dashboard."),
            ("Can it answer rate questions?", "Yes. It answers from a rate card your team maintains, so prices stay correct without changing the bot."),
            ("Have you built this before?", "Yes. IMADI Tech built a WhatsApp claims bot and dashboard for a logistics company in the United Kingdom, where staff raise, approve or reject claims from one place."),
        ],
    },
    {
        "slug": "dubai-uae",
        "nav": "Dubai & UAE",
        "title": "AI WhatsApp Chatbot & Automation in Dubai, UAE | IMADI Tech",
        "description": "AI WhatsApp chatbots for Dubai and UAE businesses: instant English and Arabic replies, quotations, follow-ups and a lead dashboard. From AED 2,200.",
        "eyebrow": "WhatsApp automation · Dubai & UAE",
        "h1": "AI-powered WhatsApp chatbot and automation for Dubai and UAE businesses",
        "extra": """
        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">In dirhams</div><h2>What it costs in AED</h2>
            <p class="section-intro">The prices above are quoted in US dollars. These are the approximate dirham equivalents, so you can judge the budget without converting.</p></div>
            <ul style="line-height:1.9;">
                <li><strong>Starter</strong> &mdash; about AED 2,200, live in one to two weeks</li>
                <li><strong>Core</strong> &mdash; about AED 5,500 to AED 10,300, two to four weeks</li>
                <li><strong>System</strong> &mdash; from about AED 23,900, six to ten weeks</li>
                <li><strong>Monthly support</strong> &mdash; from about AED 440</li>
            </ul>
            <p>Meta's own per-message charges are billed to your business by Meta and are separate from these figures.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Who it suits</div><h2>Which UAE businesses use WhatsApp automation</h2></div>
            <p>It fits any business where the sale starts with a WhatsApp message:</p>
            <ul style="line-height:1.9;">
                <li><strong>Building materials and trading companies</strong> &mdash; getting a quotation out fast, and following up before the buyer goes to another supplier.</li>
                <li><strong>Marketing and media agencies</strong> &mdash; answering ad enquiries within seconds and passing the serious ones to the sales team.</li>
                <li><strong>Furniture, kitchens and interiors</strong> &mdash; collecting measurements and photos in the chat, then booking the site visit.</li>
                <li><strong>Logistics and delivery</strong> &mdash; shipment updates and booking requests, without staff typing the same reply all day.</li>
            </ul>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Language and working hours</div><h2>English and Arabic, on your business day</h2></div>
            <p>The assistant replies in whichever language the customer writes in. Someone can open in Arabic, switch to English halfway, and the conversation still follows. Your team reads every chat in one dashboard whichever language it came in.</p>
            <p>Karachi is one hour behind Dubai, so the working day overlaps almost completely. I have visited Dubai several times and I know how business is done there. Projects run over WhatsApp, email and video calls, and you see a working demo before paying for the full build.</p>
        </section>
""",
        "intro": ("In the UAE, customers expect a fast reply on WhatsApp, often in English, sometimes in Arabic. "
                  "IMADI Tech builds AI assistants and follow-up automation that answer every inquiry from your ads instantly, "
                  "qualify the lead, send a quotation, and keep following up, with every lead visible in one dashboard."),
        "problems": [
            ("Inquiries that go silent", "Many customers ask for a price or quotation and then stop replying, and nobody follows up in time."),
            ("Ads without a fast response", "Meta and Google ads bring inquiries at all hours, but replies wait for office time."),
            ("No view of the pipeline", "Leads arriving by WhatsApp and email are hard to track from first message to sale."),
        ],
        "features": [
            "Instant WhatsApp replies in English, with Arabic where needed",
            "Lead qualification: product, quantity, emirate and timeline",
            "Quotations sent on WhatsApp or email",
            "Automatic follow-ups for inquiries that go quiet",
            "One dashboard for WhatsApp and email leads",
            "Built and supported remotely, working in your time zone",
        ],
        "chat": [("in", "Hi, do you supply 500 units to Abu Dhabi? Need a quote."),
                 ("out", "Hi! Yes, we deliver across the UAE. Which product and size do you need?"),
                 ("in", "The 60cm model"),
                 ("out", "Thanks! I'm preparing your quotation now and will send it here in a moment.")],
        "proof": [("company-monitor", "For a multi-branch business in Nairobi, Kenya: every WhatsApp lead and conversation across branches, in one dashboard."),
                  ("uk-logistics-whatsapp", "A WhatsApp bot running a full claims process for an international client.")],
        "faq": [
            ("How much does WhatsApp automation cost for a UAE business?", "A starter build begins at $600 and goes live in one to two weeks. A full build with lead qualification, quotations, follow-ups and a dashboard is $1,500 to $2,800 and takes two to four weeks. A system with ordering or billing behind it starts at $6,500. Monthly support starts at $120, and Meta's own per-message charges are billed to you separately by Meta."),
            ("Do you work with clients in the UAE?", "Yes. IMADI Tech works remotely with clients outside Pakistan and has delivered projects for international clients: a WhatsApp claims bot and ERP for a logistics company in the UK, and Company Monitor, a WhatsApp lead-monitoring dashboard for a multi-branch business in Nairobi, Kenya."),
            ("Can the assistant reply in Arabic?", "The assistant can be set up for English and Arabic replies, depending on your customers."),
            ("Can it follow up on email inquiries too?", "Yes. Follow-up automation can cover both WhatsApp and email inquiries, with every lead tracked in one dashboard."),
        ],
    },
    {
        "slug": "united-kingdom",
        "nav": "United Kingdom",
        "title": "WhatsApp Automation for UK Businesses | IMADI Tech",
        "description": "WhatsApp automation for UK companies: guided claim filing, order enquiries, follow-ups and a dashboard. Two platforms already live for a UK client.",
        "eyebrow": "WhatsApp automation · United Kingdom",
        "h1": "WhatsApp automation for businesses in the United Kingdom",
        "intro": ("Two of the platforms IMADI Tech has built are already running for a logistics company in the United Kingdom: "
                  "a WhatsApp bot that handles the full damage-claims process, and a custom ERP with UK VAT and credit notes behind it. "
                  "The same approach suits any UK business whose customers message first and whose paperwork then has to be chased by hand."),
        "problems": [
            ("Enquiries that arrive after the office closes", "Customers message in the evening or at the weekend, and the reply waits until Monday, by which time some have gone elsewhere."),
            ("Paperwork spread across email threads", "Claims, order changes and documents arrive as long threads with photos and PDFs attached in the wrong places."),
            ("No single view of what is still open", "Without one dashboard, nobody can say quickly which enquiries or claims are waiting, approved or rejected."),
        ],
        "features": [
            "Built on the official WhatsApp Business Platform, with Meta's business verification completed",
            "Guided conversations that collect the details, photos and documents you actually need",
            "A dashboard where your team reviews, approves or rejects each case",
            "Automatic follow-ups for customers who go quiet",
            "Your business keeps ownership of the WhatsApp number, the data and the hosting account",
            "Working hours overlap the UK morning, with support arranged around your day",
        ],
        "chat": [("in", "Hi, one of the pallets arrived damaged. What do I do?"),
                 ("out", "Sorry to hear that. Please send the consignment number, then photos of the label and the damage."),
                 ("in", "CN-44821, photos attached 📷"),
                 ("out", "Thank you. Claim CLM-1043 is open and with our claims team. You'll get an update here.")],
        "proof": [("uk-logistics-whatsapp", "A WhatsApp bot running a UK logistics company's damage-claims process end to end."),
                  ("uk-logistics-erp", "The ERP and accounting platform behind it, with UK VAT and credit notes.")],
        "faq": [
            ("How much does WhatsApp automation cost for a UK business?", "A starter build begins at £600 and goes live in one to two weeks. A full build with guided conversations, follow-ups and a dashboard is £1,500 to £3,000 and takes two to four weeks. A system with an ERP or billing platform behind it starts at £5,500. Monthly support starts at £100, and Meta's own per-message charges are billed to you separately by Meta."),
            ("Have you worked with clients in the UK?", "Yes. IMADI Tech has delivered two live platforms for a logistics company in the United Kingdom: a WhatsApp claims bot and a custom ERP and accounting platform that handles UK VAT and credit notes."),
            ("Where does our data live, and who owns it?", "The WhatsApp number, the hosting account and the data stay in your business's name. IMADI Tech builds and supports the system on infrastructure chosen with you, and works to whatever data-handling rules your business already follows."),
            ("Do we need the WhatsApp Business API?", "Yes, for anything beyond simple away messages. IMADI Tech connects your number to Meta's official WhatsApp Business Platform and completes Meta's verification as part of the build."),
            ("Do you work remotely with UK clients?", "Yes. Both UK platforms were built and are supported remotely from Karachi, with calls arranged in UK hours."),
        ],
    },
    {
        "slug": "canada",
        "nav": "Canada",
        "title": "WhatsApp Automation for Canadian Businesses | IMADI Tech",
        "description": "Ordering, catalogue and enquiry automation for Canadian wholesalers and distributors, from the team behind a live wholesale food distribution site.",
        "eyebrow": "WhatsApp automation · Canada",
        "h1": "WhatsApp automation and ordering for businesses in Canada",
        "intro": ("IMADI Tech built and launched the website for FIRMM Traders, a wholesale food distribution business in Canada, "
                  "with 79 products listed by pack size and brand. Wholesale and distribution businesses usually take their repeat orders in chat, "
                  "which is exactly the work a WhatsApp system can take over: the catalogue, the order, the confirmation and the invoice."),
        "problems": [
            ("Repeat orders typed out by hand", "The same buyers order the same items every week, and someone re-enters each order into the system."),
            ("Pack sizes and prices asked again and again", "Buyers message to check a pack size, a brand or this week's price before they commit."),
            ("Orders split between chat, phone and email", "By the end of the day nobody is certain which orders came in or which were confirmed."),
        ],
        "features": [
            "A product catalogue the buyer can browse inside WhatsApp, by brand and pack size",
            "Repeat orders placed in chat and confirmed back in the same conversation",
            "Invoices generated and sent without re-typing the order",
            "Price and stock answers from a list your team maintains",
            "Every order visible in one dashboard, with the chat attached",
            "A public website and the ordering system kept in step with each other",
        ],
        "chat": [("in", "Do you have the 5kg basmati in stock this week?"),
                 ("out", "Yes, the 5kg pack is in stock. Would you like your usual 20 cases?"),
                 ("in", "Make it 25 this time"),
                 ("out", "Done. 25 cases confirmed, and your invoice is on the way here.")],
        "proof": [("firmm-traders", "A live wholesale food distribution website in Canada, with 79 products by pack size and brand."),
                  ("alico", "Orders, quotations, challans and invoices generated in one app and shared on WhatsApp.")],
        "faq": [
            ("How much does WhatsApp automation cost for a Canadian business?", "A starter build begins at CAD 900 and goes live in one to two weeks. A full ordering build with repeat orders, invoices and a dashboard is CAD 2,200 to CAD 4,000 and takes two to four weeks. A system that also covers the website and catalogue starts at CAD 8,000. Monthly support starts at CAD 150, and Meta's own per-message charges are billed to you separately by Meta."),
            ("Have you worked with a Canadian client?", "Yes. IMADI Tech built the website for FIRMM Traders, a wholesale food distribution business in Canada, which has been live since November 2026 with 79 products listed by pack size and brand."),
            ("Can buyers order from a catalogue on WhatsApp?", "Yes. The assistant can show products by brand and pack size, take the order in the chat and confirm it back, so nobody re-types it afterwards."),
            ("Can it work alongside our existing website?", "Yes. The website and the ordering system can share the same product list, so a price or pack-size change is made once."),
            ("Do you work remotely with Canadian clients?", "Yes. The FIRMM Traders site was built and launched remotely from Karachi, with calls arranged around Canadian hours."),
        ],
    },
]


PRICING_NOTE = ("Every project is quoted after a short call, because the price depends on how many conversation flows you need, "
                "what the system connects to, and whether a dashboard or an ERP sits behind it. "
                "Meta's own per-message charges are billed to your business by Meta and are separate from the figures below.")

PRICING = {
    "pakistan": {
        "currency": "PKR", "low": 55000, "high": 400000,
        "tiers": [
            ("Starter", "from PKR 55,000", "1–2 weeks",
             "Instant replies, a product and price menu, lead capture and a simple dashboard, on Meta's official WhatsApp Business Platform."),
            ("Core", "PKR 120,000–250,000", "2–4 weeks",
             "Guided conversations, quotations or invoices generated from your price list, automatic follow-ups, and a dashboard your team works from."),
            ("System", "from PKR 400,000", "6–10 weeks",
             "The bot plus the system behind it: ERP, billing, stock or reporting, built around how your business already runs."),
        ],
        "support": "Monthly support, which keeps the system online and your answers and prices up to date, starts at PKR 8,000.",
    },
    "united-kingdom": {
        "currency": "GBP", "low": 600, "high": 5500,
        "tiers": [
            ("Starter", "from £600", "1–2 weeks",
             "Instant replies, a service or price menu, enquiry capture and a simple dashboard, on Meta's official WhatsApp Business Platform."),
            ("Core", "£1,500–£3,000", "2–4 weeks",
             "Guided conversations that collect the details and documents you need, automatic follow-ups, and a dashboard where your team approves or rejects each case."),
            ("System", "from £5,500", "6–10 weeks",
             "The bot plus the platform behind it, as built for a UK logistics client: ERP, VAT, credit notes and reporting."),
        ],
        "support": "Monthly support, covering hosting, updates and changes to your flows, starts at £100.",
    },
    "dubai-uae": {
        "currency": "USD", "low": 600, "high": 6500,
        "tiers": [
            ("Starter", "from $600", "1–2 weeks",
             "Instant replies to your ad enquiries, a product and price menu, lead capture and a simple dashboard."),
            ("Core", "$1,500–$2,800", "2–4 weeks",
             "Lead qualification, quotations sent on WhatsApp or email, automatic follow-ups for enquiries that go quiet, and one dashboard for the pipeline."),
            ("System", "from $6,500", "6–10 weeks",
             "The bot plus the system behind it: ordering, billing, stock or reporting, connected to your existing tools."),
        ],
        "support": "Monthly support, covering hosting, updates and changes to your flows, starts at $120.",
    },
    "canada": {
        "currency": "CAD", "low": 900, "high": 8000,
        "tiers": [
            ("Starter", "from CAD 900", "1–2 weeks",
             "Instant replies, a catalogue of products by brand and pack size, order capture and a simple dashboard."),
            ("Core", "CAD 2,200–4,000", "2–4 weeks",
             "Repeat orders placed and confirmed in chat, invoices generated without re-typing, follow-ups, and every order in one dashboard."),
            ("System", "from CAD 8,000", "6–10 weeks",
             "The ordering system plus the website and catalogue behind it, kept in step so a price or pack size is changed once."),
        ],
        "support": "Monthly support, covering hosting, updates and catalogue changes, starts at CAD 150.",
    },
}


def _pricing(key):
    p = PRICING[key]
    rows = "".join(
        f'<div class="card"><div class="eyebrow">{e(name)} · {e(weeks)}</div>'
        f'<h3 style="margin:6px 0 10px;">{e(price)}</h3><p>{e(desc)}</p></div>'
        for name, price, weeks, desc in p["tiers"])
    return f'''
        <section class="wrap section" id="pricing">
            <div class="section-head"><div class="eyebrow">Pricing</div><h2>What it costs</h2>
            <p class="section-intro">{e(PRICING_NOTE)}</p></div>
            <div class="grid three">{rows}</div>
            <p style="margin-top:18px;">{e(p["support"])}</p>
        </section>
'''


def _pricing_ld(key, url, name):
    p = PRICING[key]
    return {"@type": "AggregateOffer", "@id": url + "#offers", "name": name,
            "priceCurrency": p["currency"], "lowPrice": p["low"], "highPrice": p["high"],
            "offerCount": len(p["tiers"]), "url": url, "offeredBy": {"@id": ORG_ID}}


def _card_grid(items):
    return "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in items)


def _chat(msgs):
    rows = "".join(f'<div class="chat-msg chat-{side}">{e(t)}</div>' for side, t in msgs)
    return f'<div class="chat-demo" aria-label="Example WhatsApp conversation">{rows}<p class="chat-note">Example conversation</p></div>'


def _faq(items):
    return "".join(f'''
                <details class="faq-item">
                    <summary><h3 class="faq-q">{e(q)}</h3></summary>
                    <p>{e(a)}</p>
                </details>''' for q, a in items)


def industry_page(ind, projects_by_slug):
    path = f"/whatsapp-automation/{ind['slug']}/"
    proof = "".join(
        f'<a class="card project-card" href="/case-study/{s}/"><h3>{e(projects_by_slug[s]["name"].split(":")[0])}</h3>'
        f'<p>{e(text)}</p><span class="arrow">Read the {e(projects_by_slug[s]["name"].split(":")[0])} case study →</span></a>'
        for s, text in ind["proof"] if s in projects_by_slug)
    others = " · ".join(f'<a href="/whatsapp-automation/{o["slug"]}/">{e(o["nav"])}</a>' for o in INDUSTRIES if o is not ind)
    body = f'''
        <section class="wrap page-hero">
            <div class="eyebrow">{e(ind["eyebrow"])}</div>
            <h1>{e(ind["h1"])}</h1>
            <p>{e(ind["intro"])}</p>
            <div class="hero-actions" style="margin-top:22px;">
                <a class="btn primary" href="{WA_MARIA}" target="_blank" rel="noopener" data-track="industry_whatsapp">Book a free 10-minute demo on WhatsApp</a>
                <a class="btn" href="/whatsapp-automation/">How it works</a>
            </div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">The problem</div><h2>Where leads get lost</h2></div>
            <div class="grid three">{_card_grid(ind["problems"])}</div>
        </section>

        <section class="wrap section">
            <div class="grid two industry-split">
                <div>
                    <div class="section-head"><div class="eyebrow">What it does</div><h2>What your WhatsApp assistant handles</h2></div>
                    <ul class="feature-list">{"".join(f"<li>{e(f)}</li>" for f in ind["features"])}</ul>
                </div>
                {_chat(ind["chat"])}
            </div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Proof</div><h2>Related work by IMADI Tech</h2></div>
            <div class="grid two">{proof}</div>
        </section>
{_pricing(ind["slug"]) if ind["slug"] in PRICING else ""}
{ind.get("extra", "")}
        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">FAQ</div><h2>Common questions</h2></div>
            <div class="faq-list">{_faq(ind["faq"])}</div>
            <p style="margin-top:16px;">More answers in the <a href="/faq/">full FAQ</a>.</p>
        </section>

        <section class="wrap section">
            <div class="card feature center" style="padding:44px;text-align:center;">
                <h2>See it working for your business</h2>
                <p style="max-width:520px;margin:0 auto 24px;">A free 10-minute demo, set up around a business like yours.</p>
                <a class="btn primary" href="{WA_MARIA}" target="_blank" rel="noopener">Book a demo on WhatsApp</a>
                <p style="margin:18px 0 0;">Other industries: {others}</p>
            </div>
        </section>
'''
    ld = [
        {"@type": "Service", "@id": SITE_URL + path + "#service", "name": ind["h1"],
         "serviceType": "WhatsApp chatbot and lead automation", "description": ind["description"],
         "provider": {"@id": ORG_ID}, "url": SITE_URL + path,
         "audience": {"@type": "BusinessAudience", "audienceType": ind["nav"]}},
        {"@type": "FAQPage", "@id": SITE_URL + path + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ind["faq"]]},
        breadcrumb([("Home", "/"), ("WhatsApp Automation", "/whatsapp-automation/"), (ind["nav"], path)]),
    ]
    if ind["slug"] in PRICING:
        ld.append(_pricing_ld(ind["slug"], SITE_URL + path, ind["h1"]))
    write(path + "index.html", page(ind["title"], ind["description"], path, body, ld=ld))
    return path


# ------------------------------------------------------------------- BLOG ---
# Each post: slug, title, description, date (ISO), and body HTML.
POSTS = [
    {
        "slug": "whatsapp-chatbot-cost-pakistan",
        "title": "What a WhatsApp chatbot costs in Pakistan",
        "description": "What you actually pay for when you set up a WhatsApp chatbot in Pakistan: the build, monthly support, and Meta's own per-message charges, explained simply.",
        "date": "2026-10-25",
        "body": f'''
            <p class="post-lead"><strong>Short answer:</strong> a WhatsApp chatbot has three costs. A one-time setup fee to build it, a monthly fee for hosting and support, and Meta's own WhatsApp charges, which Meta bills to your business directly. How much each one comes to depends mostly on how many conversations you have and how much the bot needs to do.</p>

            <h2>1. The setup (one time)</h2>
            <p>This is the work of building the assistant around your business. It usually covers:</p>
            <ul>
                <li>Mapping your products, price list and the questions customers ask every day</li>
                <li>Writing the conversation: greetings, qualifying questions, hand-off to your team</li>
                <li>Connecting your number to Meta's official WhatsApp Business Platform and completing Meta's verification</li>
                <li>Extras such as PDF quotations, automatic follow-ups or a lead dashboard</li>
            </ul>
            <p>A simple bot that answers common questions costs far less than one that sends quotations, follows up and feeds a dashboard. These are the ranges IMADI Tech works to in Pakistan:</p>
            <ul>
                <li><strong>From PKR 55,000</strong> &mdash; instant replies, a product and price menu, lead capture and a simple dashboard. Live in one to two weeks.</li>
                <li><strong>PKR 120,000 to PKR 250,000</strong> &mdash; guided conversations, quotations or invoices generated from your price list, automatic follow-ups, and a dashboard your team works from. Two to four weeks.</li>
                <li><strong>From PKR 400,000</strong> &mdash; the bot plus the system behind it: ERP, billing, stock or reporting. Six to ten weeks.</li>
            </ul>
            <p>Monthly support starts at PKR 8,000. An exact quote still comes after a short call about your workflow, because the number of flows and what the system connects to move the figure more than anything else.</p>

            <h2>2. Hosting and support (monthly)</h2>
            <p>The bot runs on a server around the clock. The monthly fee covers keeping it online, updating answers and prices, fixing anything that breaks, and adjusting the flows as you learn what customers ask.</p>

            <h2>3. Meta's WhatsApp charges (paid to Meta)</h2>
            <p>Meta charges per <em>delivered message</em>, depending on the message category and the customer's country. Pakistan has its own rate on Meta's rate card. In broad terms, as of October 2026:</p>
            <ul>
                <li><strong>Messages from customers are free.</strong> You're never charged for what customers send you.</li>
                <li><strong>Service replies:</strong> each business number gets 1,000 free service messages a month, then they're charged.</li>
                <li><strong>Marketing, utility and authentication templates</strong> (for example, a follow-up sent after 24 hours, or an order update) are charged per message at Meta's published rates.</li>
                <li><strong>Click-to-WhatsApp ads:</strong> when someone messages you from one of these ads and you reply within 24 hours, Meta opens a free entry point window (up to 7 days) for your messages to that customer.</li>
            </ul>
            <p>Meta updates these rules regularly, so check <a href="https://developers.facebook.com/docs/whatsapp/pricing" target="_blank" rel="noopener">Meta's WhatsApp pricing page</a> for the latest rates. For most small businesses, Meta's charges are small next to the value of the sales a fast reply wins back.</p>

            <h2>WhatsApp Business app vs a chatbot</h2>
            <p>The free WhatsApp Business app is fine for a handful of chats a day, with quick replies and an away message. Once you get many inquiries from ads, or need quotations, follow-ups and more than one person answering, a chatbot on the WhatsApp Business Platform starts to pay for itself.</p>

            <h2>How to keep the cost down</h2>
            <ul>
                <li>Start with the one flow that loses you the most sales, usually first replies and follow-ups</li>
                <li>Keep prices in a sheet you update yourself, so changes don't need a developer</li>
                <li>Answer inside the 24-hour window, where replies to customers cost less</li>
                <li>Add quotations and a dashboard once the basics are working</li>
            </ul>

            <div class="card" style="margin-top:28px;">
                <h3 style="margin-top:0;">Want an exact figure for your business?</h3>
                <p>IMADI Tech gives you a fixed quote after a free 10-minute demo. <a href="{WA_MARIA}" target="_blank" rel="noopener">Message us on WhatsApp</a> or read <a href="/whatsapp-automation/">how the WhatsApp lead system works</a>.</p>
            </div>
''',
    },
    {
        "slug": "whatsapp-business-app-vs-chatbot",
        "title": "WhatsApp Business App vs Chatbot",
        "description": "When the free WhatsApp Business app is enough, when a chatbot on the WhatsApp Business Platform is worth it, and how to tell which stage your business is at.",
        "date": "2026-11-16",
        "body": f'''
            <p class="post-lead"><strong>Short answer:</strong> stay on the free WhatsApp Business app while one person can answer every chat the same day. Move to a chatbot on the WhatsApp Business Platform when inquiries arrive faster than your team can reply, or when you need quotations, follow-ups and a record of every lead.</p>

            <h2>What the free WhatsApp Business app gives you</h2>
            <ul>
                <li>A business profile with your address, hours and catalogue</li>
                <li>A greeting message, an away message and saved quick replies</li>
                <li>Labels to sort chats, such as "new customer" or "payment pending"</li>
                <li>Use on your phone plus a few linked devices</li>
            </ul>
            <p>For a shop that gets a handful of chats a day, this is enough, and it costs nothing.</p>

            <h2>Where the app starts to struggle</h2>
            <ul>
                <li><strong>Late replies.</strong> Messages that arrive at night or during a busy hour wait until someone picks up the phone.</li>
                <li><strong>No follow-up.</strong> A customer who asks the price and goes quiet is rarely contacted again.</li>
                <li><strong>Quotations by hand.</strong> Every quote is typed or photographed again for each customer.</li>
                <li><strong>No record.</strong> When a salesperson leaves or a phone is lost, the leads go with it.</li>
            </ul>

            <h2>What a chatbot on the WhatsApp Business Platform adds</h2>
            <p>The WhatsApp Business Platform is Meta's official way to connect software to a business number. A chatbot built on it can:</p>
            <ul>
                <li>Reply to every inquiry within seconds, at any hour</li>
                <li>Ask qualifying questions and share designs and price ranges from a sheet you update yourself</li>
                <li>Send quotations as PDF documents</li>
                <li>Follow up automatically with customers who go quiet</li>
                <li>Put every lead in one dashboard and hand the chat to your salesperson when the customer is ready</li>
            </ul>
            <p>The trade-off is cost. There is a setup fee, a monthly fee, and Meta's own per-message charges. See <a href="/blog/whatsapp-chatbot-cost-pakistan/">how much a WhatsApp chatbot costs in Pakistan</a>.</p>

            <h2>A simple way to decide</h2>
            <p>Answer three questions about last week:</p>
            <ul>
                <li>Did any customer wait more than an hour for a first reply?</li>
                <li>Did anyone who asked for a price never hear from you again?</li>
                <li>Could you list every inquiry you received, and what happened to each one?</li>
            </ul>
            <p>If the first two are "yes" or the third is "no", you are already losing sales the app cannot win back, and automation will usually pay for itself.</p>

            <h2>Will I lose my number or my chats?</h2>
            <p>You keep your business number. Before setup, IMADI Tech checks with you whether your number can stay on the WhatsApp Business app alongside the platform or whether a separate number is better, so you know exactly what happens to your existing chats.</p>

            <div class="card" style="margin-top:28px;">
                <h3 style="margin-top:0;">Not sure which stage you are at?</h3>
                <p>A free 10-minute demo shows the assistant replying, qualifying a lead and sending a quotation. <a href="{WA_MARIA}" target="_blank" rel="noopener">Message us on WhatsApp</a> or read <a href="/whatsapp-automation/">how the WhatsApp lead system works</a>.</p>
            </div>
''',
    },
    {
        "slug": "why-businesses-lose-whatsapp-leads",
        "title": "5 Reasons Businesses Lose WhatsApp Leads",
        "description": "Slow first replies, no follow-up, late quotations, no lead record, one overloaded phone: the five places WhatsApp enquiries are lost, and how to fix each.",
        "date": "2026-11-16",
        "body": f'''
            <p class="post-lead"><strong>Short answer:</strong> most WhatsApp leads are not lost on price. They are lost because the first reply came late, nobody followed up, the quotation took too long, the inquiry was never written down, or one phone could not keep up.</p>

            <h2>1. The first reply comes too late</h2>
            <p>Someone who taps your ad is interested right now, and is often messaging two or three other businesses at the same moment. The one that answers first usually gets the conversation.</p>
            <p><strong>Fix:</strong> an instant first reply at any hour that greets the customer and asks what they need, even if a person takes over later.</p>

            <h2>2. Nobody follows up</h2>
            <p>A customer asks the price, says "I'll let you know" and disappears. Most teams never message that person again, because nobody remembers to.</p>
            <p><strong>Fix:</strong> scheduled follow-ups that go out automatically after a day or a few days, and stop as soon as the customer replies.</p>

            <h2>3. The quotation takes too long</h2>
            <p>In furniture, kitchens, building supplies and logistics, every order needs a quotation. If preparing one takes a day, the customer has already heard from someone else.</p>
            <p><strong>Fix:</strong> collect sizes, photos and requirements in the chat, then send the quotation as a PDF on WhatsApp from a price sheet you control.</p>

            <h2>4. Inquiries are never recorded</h2>
            <p>If leads live only inside chats on a salesperson's phone, the owner cannot see how many came in, which were answered, or which turned into orders.</p>
            <p><strong>Fix:</strong> one dashboard where every lead is listed with its status, so nothing depends on memory.</p>

            <h2>5. One phone, one person</h2>
            <p>When all inquiries go to a single phone, a busy hour or a day off means unanswered customers.</p>
            <p><strong>Fix:</strong> let an assistant handle first replies, common questions and reminders, and hand the conversation to your salesperson when the customer asks for a person or is ready to buy.</p>

            <h2>Where to start</h2>
            <p>Do not automate everything at once. Start with the flow that loses you the most sales, which is usually first replies and follow-ups, and add quotations and a dashboard once those are working. If you are still deciding whether you need automation at all, read <a href="/blog/whatsapp-business-app-vs-chatbot/">WhatsApp Business app or a WhatsApp chatbot</a>.</p>

            <div class="card" style="margin-top:28px;">
                <h3 style="margin-top:0;">See it on your own business</h3>
                <p>IMADI Tech builds this system for small and mid-sized businesses. <a href="{WA_MARIA}" target="_blank" rel="noopener">Message us on WhatsApp</a> for a free 10-minute demo, or read <a href="/whatsapp-automation/">how the WhatsApp lead system works</a>.</p>
            </div>
''',
    },
]


def _other_posts(slug):
    """Every post links to the others, so the three WhatsApp articles read as
    one topic rather than three loose pages."""
    others = [p for p in sorted(POSTS, key=lambda p: p["date"], reverse=True)
              if p["slug"] != slug]
    links = [f'<a href="/blog/{p["slug"]}/">{e(p["title"])}</a>' for p in others]
    links.append('<a href="/what-is-whatsapp-automation/">What WhatsApp automation means</a>')
    return " · ".join(links)


def blog_post(post):
    path = f"/blog/{post['slug']}/"
    body = f'''
        <article class="wrap page-hero post">
            <div class="eyebrow"><a href="/blog/">Blog</a> · {e(post["date"])}</div>
            <h1>{e(post["title"])}</h1>
            <p class="post-byline">By <a href="/about/">Maria Aziz</a>, founder of IMADI Tech</p>
            <div class="post-body">{post["body"]}</div>

            <aside class="card" style="margin-top:36px;" aria-labelledby="author-bio">
                <h2 id="author-bio" style="margin-top:0;">About the author</h2>
                <p><strong>Maria Aziz</strong> is the founder of IMADI Tech, an AI automation company in Karachi,
                Pakistan. She builds WhatsApp chatbots and lead automation, custom ERP systems and SaaS products,
                designing the architecture and writing the software herself. Her client platforms are live and in
                daily use in Pakistan, the United Kingdom and Kenya, and she has delivered client
                websites in Canada. She holds a specialisation certificate in
                AI, machine learning and deep learning from IBA Karachi.</p>
                <p style="margin-bottom:0;"><a href="/about/">More about Maria</a> ·
                <a href="/work/">See the work</a> ·
                <a href="https://www.linkedin.com/in/maria-aziz-ai/" target="_blank" rel="noopener">LinkedIn</a></p>
            </aside>

            <aside class="card" style="margin-top:20px;" aria-labelledby="more-reading">
                <h2 id="more-reading" style="margin-top:0;font-size:1.05rem;">Read next</h2>
                <p style="margin-bottom:0;">{_other_posts(post['slug'])}</p>
            </aside>
        </article>
'''
    ld = [
        {"@type": "BlogPosting", "@id": SITE_URL + path + "#post", "headline": post["title"], "description": post["description"],
         "datePublished": post["date"], "dateModified": post["date"], "url": SITE_URL + path, "inLanguage": "en",
         "author": {"@id": PERSON_ID}, "publisher": {"@id": ORG_ID}, "isPartOf": {"@id": WEBSITE_ID},
         "mainEntityOfPage": SITE_URL + path},
        breadcrumb([("Home", "/"), ("Blog", "/blog/"), (post["title"], path)]),
    ]
    write(path + "index.html", page(f"{post['title']} | IMADI Tech", post["description"], path, body, ld=ld))
    return path


def blog_index():
    items = "".join(
        f'<a class="card project-card" href="/blog/{p["slug"]}/"><div class="eyebrow">{e(p["date"])}</div>'
        f'<h3>{e(p["title"])}</h3><p>{e(p["description"])}</p><span class="arrow">Read the article →</span></a>'
        for p in sorted(POSTS, key=lambda p: p["date"], reverse=True))
    body = f'''
        <section class="wrap page-hero">
            <div class="eyebrow">IMADI Tech · Blog</div>
            <h1>WhatsApp automation, explained</h1>
            <p>Practical answers for business owners about WhatsApp chatbots, lead follow-up and automation.</p>
        </section>
        <section class="wrap section" style="padding-top:8px;"><div class="grid two">{items}</div></section>
'''
    write("/blog/index.html", page("Blog | IMADI Tech", "Practical articles on WhatsApp chatbots, lead follow-up and business automation from IMADI Tech in Karachi.", "/blog/", body,
                                   ld=[breadcrumb([("Home", "/"), ("Blog", "/blog/")])]))
    return "/blog/"


# ------------------------------------------------------- US landing page ---
# Landing page for ads aimed at US businesses. Leads with international
# client work (UK, Kenya) rather than local positioning.
US_PATH = "/ai-automation-for-business/"
US_PROBLEMS = [
    ("Leads that never get a reply", "Inquiries arrive from ads, your website and email at all hours, and the ones that wait until morning often go to a competitor."),
    ("Follow-up that depends on memory", "A customer asks for a quote and goes quiet. Without a system, nobody contacts them again."),
    ("Work spread across too many tools", "Quotes, invoices, stock and accounts live in separate apps and spreadsheets, so nobody sees the full picture."),
]
US_FEATURES = [
    "Instant replies to new inquiries, with qualifying questions",
    "Quotations sent automatically by email or WhatsApp",
    "Follow-up sequences for customers who go quiet, stopping as soon as they reply",
    "One dashboard showing every lead and its status",
    "Custom ERP and business software: quotations, invoices, stock, ledgers and accounting",
    "Built and supported remotely by the person who designs it",
]
US_PROOF = [
    ("uk-logistics-erp", "For a logistics company in the United Kingdom: 13 integrated modules with double-entry accounting, UK VAT reporting, inventory and bank reconciliation, covered by 358 automated tests."),
    ("uk-logistics-whatsapp", "For the same UK client: instant rate quotes, order inquiries and a step-by-step damage claims process, with one dashboard to review and approve claims."),
    ("company-monitor", "For a multi-branch business in Nairobi, Kenya: every customer inquiry reaching branch numbers feeds one secure management dashboard."),
]
US_FAQ = [
    ("Do you work with clients in the United States?",
     "Yes. IMADI Tech works remotely with clients outside Pakistan and has delivered live platforms for a logistics company in the United Kingdom and a multi-branch business in Nairobi, Kenya. Projects are scoped, built and supported online."),
    ("What does a project cost?",
     "Each project gets a fixed quote after a free 10-minute call about your workflow. Automation projects have a one-time setup fee plus monthly support; custom software is quoted by scope."),
    ("How do we work together across time zones?",
     "Work is agreed in writing before it starts, with a timeline. Day-to-day communication runs over email and messaging, and calls are scheduled at a time that suits both sides."),
    ("Who builds the system?",
     "Maria Aziz, the founder of IMADI Tech, designs the architecture and builds the system herself, using Python, FastAPI, PostgreSQL, React and TypeScript, with large language models where AI adds real value."),
]


def us_page(projects_by_slug):
    proof = "".join(
        f'<a class="card project-card" href="/case-study/{s}/"><h3>{e(projects_by_slug[s]["name"].split(":")[0])}</h3>'
        f'<p>{e(text)}</p><span class="arrow">Read the case study →</span></a>'
        for s, text in US_PROOF if s in projects_by_slug)
    # This page used to target "US & UK", which put it in competition with the
    # per-country WhatsApp pages. It now owns the work those pages do not:
    # ERP, billing and custom software. Geography is handled by the market pages,
    # which it links to below, so no two pages chase the same query.
    title = "Custom ERP & Business Software Development | IMADI Tech"
    description = ("Custom ERP, billing and business software built around your own workflow, including "
                   "13 live modules with UK VAT and 358 automated tests for a logistics client.")
    h1 = "Custom ERP and business software, built around how you work"
    body = f"""
        <section class="wrap page-hero">
            <div class="eyebrow">AI automation · Custom software · International clients</div>
            <h1>{e(h1)}</h1>
            <p>Some work does not fit a chatbot. When quotes, invoices, stock, ledgers and accounts are spread across separate apps and spreadsheets, what you need is one system built around your actual process. IMADI Tech builds that system, and the platforms below are live and in daily use in the United Kingdom and Kenya.</p>
            <div class="hero-actions" style="margin-top:22px;">
                <a class="btn primary" href="/contact/?source=us-landing" data-track="us_contact">Book a free 10-minute call</a>
                <a class="btn" href="mailto:maria@imadi.tech">Email maria@imadi.tech</a>
            </div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">The problem</div><h2>Where businesses lose time and sales</h2></div>
            <div class="grid three">{_card_grid(US_PROBLEMS)}</div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">What we build</div><h2>Systems that do the repetitive work</h2></div>
            <ul class="feature-list">{"".join(f"<li>{e(f)}</li>" for f in US_FEATURES)}</ul>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Proof</div><h2>Live systems for international clients</h2></div>
            <div class="grid three">{proof}</div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Looking for WhatsApp instead</div><h2>If the work happens in WhatsApp, start here</h2></div>
            <p>This page is about the system behind the conversation: ERP, billing, stock and reporting. If what you need is
            the conversation itself &mdash; orders, enquiries, claims and follow-ups handled inside WhatsApp &mdash; each market
            has its own page, with the prices and timelines for that country:</p>
            <p><a href="/whatsapp-chatbot-developer-pakistan/">Pakistan</a> ·
            <a href="/whatsapp-automation/dubai-uae/">Dubai &amp; UAE</a> ·
            <a href="/whatsapp-automation/united-kingdom/">United Kingdom</a> ·
            <a href="/whatsapp-automation/canada/">Canada</a></p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">FAQ</div><h2>Common questions</h2></div>
            <div class="faq-list">{_faq(US_FAQ)}</div>
        </section>

        <section class="wrap section">
            <div class="card feature center" style="padding:44px;text-align:center;">
                <h2>Tell us what is slowing your team down</h2>
                <p style="max-width:520px;margin:0 auto 24px;">A free 10-minute call, then a fixed quote in writing.</p>
                <a class="btn primary" href="/contact/?source=us-landing">Book a call</a>
            </div>
        </section>
"""
    ld = [
        {"@type": "Service", "@id": SITE_URL + US_PATH + "#service", "name": h1,
         "serviceType": "AI automation and custom business software", "description": description,
         "provider": {"@id": ORG_ID}, "url": SITE_URL + US_PATH,
         "areaServed": ["United States", "United Kingdom", "Canada", "Kenya"]},
        {"@type": "FAQPage", "@id": SITE_URL + US_PATH + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in US_FAQ]},
        breadcrumb([("Home", "/"), ("AI automation for business", US_PATH)]),
    ]
    write(US_PATH + "index.html", page(title, description, US_PATH, body, ld=ld))
    return US_PATH


def build(projects):
    by_slug = {p["slug"]: p for p in projects}
    paths = [industry_page(i, by_slug) for i in INDUSTRIES]
    paths.append(developer_page(by_slug))
    paths.append(us_page(by_slug))
    paths.append(blog_index())
    paths += [blog_post(p) for p in POSTS]
    paths.append(results_page())
    paths.append(press_page())
    return paths


def industry_links():
    """Section appended to the main service page, linking each industry page."""
    cards = "".join(
        f'<a class="card project-card" href="/whatsapp-automation/{i["slug"]}/"><h3>{e(i["nav"])}</h3>'
        f'<p>{e(i["description"])}</p><span class="arrow">WhatsApp automation for {e(i["nav"].lower())} →</span></a>'
        for i in INDUSTRIES)
    return f'''
        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">By industry</div><h2>Built for your kind of business</h2></div>
            <div class="grid two">{cards}</div>
        </section>
'''


# --------------------------------------------------------- DEVELOPER PAGE ---
DEV_PATH = "/whatsapp-chatbot-developer-pakistan/"
DEV_STACK = [
    ("WhatsApp & chatbots", "Meta WhatsApp Cloud API, WhatsApp Business API, conversation flows, PDF quotations, follow-up automation"),
    ("Backend", "Python, FastAPI, Flask, PostgreSQL, SQLAlchemy, Alembic, Pydantic, JWT and TOTP two-factor login"),
    ("Frontend & apps", "React, TypeScript, JavaScript progressive web apps (PWA) with offline mode, IndexedDB"),
    ("Cloud & data", "Firebase (Firestore, Authentication, Hosting), Google Sheets API, Cloudinary, Render, Cloudflare Pages"),
    ("Marketing automation", "Meta Graph API for Instagram and Facebook publishing, Playwright, ffmpeg, neural voiceovers, GitHub Actions schedules"),
    ("AI & documents", "Large language model assistants, Tesseract OCR, ReportLab PDFs, machine learning and NLP pipelines"),
]
DEV_WORK = [
    ("uk-logistics-whatsapp", "WhatsApp claims bot for a UK logistics company", "Python, Flask, PostgreSQL, Meta WhatsApp Cloud API"),
    ("uk-logistics-erp", "ERP and accounting platform with UK VAT", "Python, FastAPI, PostgreSQL, OCR, PDF generation"),
    ("company-monitor", "WhatsApp lead monitoring for a multi-branch business in Nairobi, Kenya", "FastAPI, PostgreSQL, React, TypeScript"),
    ("renaz", "WhatsApp-first scrap collection platform, Karachi", "FastAPI, React, TypeScript, WhatsApp Business API"),
    ("alico", "Business management PWA for a Karachi supply company", "JavaScript PWA, Firebase, offline sync"),
    ("hercommerce", "SaaS for women entrepreneurs, with its own Instagram and Facebook marketing bot", "React, TypeScript, Firebase"),
]
DEV_FAQ = [
    ("Who builds WhatsApp chatbots in Pakistan?", "Maria Aziz, founder of IMADI Tech in Karachi, is a developer who builds WhatsApp chatbots and automation on Meta's official WhatsApp Cloud API, with live systems for clients in Pakistan, the UK and Kenya, and a delivered client website in Canada."),
    ("How much does a WhatsApp chatbot cost in Pakistan?", "A starter build from IMADI Tech begins at PKR 55,000 and goes live in one to two weeks. A full build with guided conversations, quotations or invoices, follow-ups and a dashboard is PKR 120,000 to PKR 250,000 and takes two to four weeks. A system with an ERP or billing platform behind it starts at PKR 400,000. Monthly support starts at PKR 8,000, and Meta's own per-message charges are billed to your business separately by Meta."),
    ("What does Maria Aziz build with?", "Mainly Python (FastAPI and Flask), PostgreSQL, React with TypeScript, Firebase, and Meta's WhatsApp Cloud API and Graph API."),
    ("Can you work as a developer for my agency or company?", "Yes. IMADI Tech takes on full projects and also builds WhatsApp bots, dashboards and automations as a development partner for agencies and companies."),
    ("Do you build Instagram and Facebook automation too?", "Yes. IMADI Tech builds bots that design posts, carousels and reels and publish them to Instagram and Facebook on a schedule, as it did for HerCommerce and its own pages."),
]


def developer_page(projects_by_slug):
    stack = "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in DEV_STACK)
    work = "".join(
        f'<a class="card project-card" href="/case-study/{s}/"><h3>{e(t)}</h3><p>{e(st)}</p>'
        f'<span class="arrow">Read the {e(projects_by_slug[s]["name"].split(":")[0])} case study →</span></a>'
        for s, t, st in DEV_WORK if s in projects_by_slug)
    body = f'''
        <section class="wrap page-hero">
            <div class="eyebrow">Maria Aziz · Developer & founder, IMADI Tech · Karachi</div>
            <h1>WhatsApp chatbot and AI automation developer in Pakistan</h1>
            <p>Maria Aziz is a Karachi-based developer and the founder of IMADI Tech. She designs and builds WhatsApp chatbots on Meta's official Cloud API,
            lead follow-up automation, Instagram and Facebook marketing bots, and custom ERP and business software, from the database to the dashboard.
            Her client work is live for businesses in Pakistan, the United Kingdom, Canada and Kenya.</p>
            <div class="hero-actions" style="margin-top:22px;">
                <a class="btn primary" href="{WA_MARIA}" target="_blank" rel="noopener" data-track="developer_whatsapp">Discuss your project on WhatsApp</a>
                <a class="btn" href="/work/">See all work</a>
            </div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Tech stack</div><h2>What I build with</h2></div>
            <div class="grid three">{stack}</div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Shipped work</div><h2>Systems I've built</h2></div>
            <div class="grid two">{work}</div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">How I work</div><h2>From first call to live system</h2></div>
            <ul class="feature-list">
                <li>A short call to map your workflow and the questions your customers ask</li>
                <li>A working demo on your own WhatsApp flow before the full build</li>
                <li>Built on official Meta APIs, so your business number stays safe</li>
                <li>Hosting, monitoring and changes after launch</li>
                <li>Full projects, or development work for agencies and companies</li>
            </ul>
        </section>

{_pricing("pakistan")}
        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">FAQ</div><h2>Questions developers get asked</h2></div>
            <div class="faq-list">{_faq(DEV_FAQ)}</div>
        </section>

        <section class="wrap section">
            <div class="card feature center" style="padding:44px;text-align:center;">
                <h2>Need a WhatsApp or automation developer?</h2>
                <p style="max-width:520px;margin:0 auto 24px;">Tell me what you want to automate. I'll reply with how I'd build it.</p>
                <a class="btn primary" href="{WA_MARIA}" target="_blank" rel="noopener">Message Maria on WhatsApp</a>
                <p style="margin:18px 0 0;">Or email <a href="mailto:maria@imadi.tech">maria@imadi.tech</a> · <a href="https://github.com/Mariyah52" target="_blank" rel="noopener">GitHub</a></p>
            </div>
        </section>
'''
    ld = [
        {"@type": "ProfilePage", "@id": SITE_URL + DEV_PATH + "#page", "url": SITE_URL + DEV_PATH,
         "name": "Maria Aziz, WhatsApp chatbot and AI automation developer in Pakistan", "mainEntity": {"@id": PERSON_ID}},
        {"@type": "Person", "@id": PERSON_ID, "name": "Maria Aziz", "jobTitle": "Founder and developer, IMADI Tech",
         "worksFor": {"@id": ORG_ID}, "url": SITE_URL + "/about/",
         "knowsAbout": ["WhatsApp chatbot development", "Meta WhatsApp Cloud API", "Business process automation",
                        "Instagram and Facebook marketing automation", "Python", "FastAPI", "Flask", "PostgreSQL",
                        "React", "TypeScript", "Firebase", "ERP development", "Machine learning", "Natural language processing"]},
        {"@type": "FAQPage", "@id": SITE_URL + DEV_PATH + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in DEV_FAQ]},
        breadcrumb([("Home", "/"), ("WhatsApp chatbot developer", DEV_PATH)]),
    ]
    write(DEV_PATH + "index.html", page(
        "WhatsApp Chatbot Developer in Pakistan \u2014 From PKR 55,000",
        "Maria Aziz builds WhatsApp chatbots on the official Business Platform: lead capture, orders, quotations and dashboards. Starter builds from PKR 55,000.",
        DEV_PATH, body, ld=ld))
    return DEV_PATH


# ---------------------------------------------------------------------------
# First-hand data page. Answer engines cite pages that state a number, say
# where it came from and admit what it does not cover. Every figure below is
# already published on this site's own case studies - nothing is estimated,
# modelled or rounded up for effect.
RESULTS_PATH = "/whatsapp-automation-results/"

RESULTS_ROWS = [
    ("ALICO Business Suite", "Pakistan", "May 2026",
     "Daily manual work went from about two hours to about twenty minutes."),
    ("ERP &amp; Accounting Platform", "United Kingdom", "June 2026",
     "13 modules and 60 database tables, checked by 358 end-to-end tests against a real PostgreSQL database."),
    ("SHAH Enterprise Suite", "Pakistan", "July 2026",
     "Built on the ALICO foundation and adapted for a second business."),
    ("ReNaz", "Pakistan", "August 2026",
     "23+ pickups completed through WhatsApp, with one to two new requests a day."),
    ("WhatsApp Automation &amp; Operations", "United Kingdom", "September 2026",
     "Commissioned by the ERP client after that platform had been running for three months."),
    ("AI Commerce Engine", "Kenya", "October 2026",
     "Running every day, monitored twice daily, with branch-wise stock reporting."),
    ("FIRMM Traders", "Canada", "November 2026",
     "79 products published across seven categories."),
]

RESULTS_FINDINGS = [
    ("The gain is hours, not sales",
     "The largest measured change in any of these projects was time, not revenue. ALICO's daily paperwork "
     "dropped from roughly two hours to roughly twenty minutes. No client has reported a revenue figure, "
     "and this page does not claim one."),
    ("Three clients came back for a second project",
     "The UK logistics client adopted the ERP platform in June 2026 and commissioned a WhatsApp automation "
     "platform in September. Farmaz'ona agreed a second phase for a WhatsApp booking bot. FIRMM Traders "
     "agreed a second phase for further partner-brand ranges. A repeat commission is the clearest signal "
     "available that the first one worked."),
    ("Nothing has been switched off",
     "Every platform listed above is still running. The oldest has been in daily use since May 2026. "
     "Automation that quietly stops being used is a common outcome and it has not happened here yet."),
    ("Speed problems are usually hosting, not code",
     "On Farmaz'ona, page times fell from about a second to roughly 300 milliseconds by moving the database "
     "into the same region as the application. No application code changed."),
]

RESULTS_FAQ = [
    ("Does WhatsApp automation actually save time?",
     "In the one project where the before and after were both measured, yes: ALICO Enterprises went from about "
     "two hours of daily manual work to about twenty minutes. That is a single business, measured by the client, "
     "not a controlled study, and it is the only before-and-after figure IMADI Tech has."),
    ("How many businesses is this based on?",
     "Seven client platforms, live across Pakistan, the United Kingdom, Canada and Kenya, with the earliest "
     "running since May 2026. It is a small sample and should be read as first-hand experience rather than research."),
    ("Do clients come back for more work?",
     "Three of them have. The UK logistics client commissioned a second platform three months after the first "
     "went live, and two other clients have agreed second phases."),
    ("What do these numbers not tell you?",
     "They do not include revenue, profit or conversion rates, because IMADI Tech does not have access to its "
     "clients' sales figures. They also cover a small number of businesses in four countries, so they describe "
     "what happened in these projects rather than what will happen in yours."),
]


def results_page():
    rows = "".join(
        f"<tr><td><strong>{n}</strong></td><td>{c}</td><td>{d}</td><td>{w}</td></tr>"
        for n, c, d, w in RESULTS_ROWS)
    findings = "".join(
        f'<div class="card"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in RESULTS_FINDINGS)
    title = "WhatsApp Automation Results: Data From 7 Live Builds"
    description = ("First-hand numbers from seven live client platforms in Pakistan, the UK, Canada and Kenya: "
                   "time saved, tests run, products published and repeat commissions.")
    h1 = "What seven live automation projects actually changed"
    body = f"""
        <section class="wrap page-hero">
            <div class="eyebrow">First-hand data · Updated December 2026</div>
            <h1>{e(h1)}</h1>
            <p><strong>Across seven client platforms built by IMADI Tech and live since May 2026, the clearest
            measured result is time rather than money: one client's daily paperwork fell from about two hours to
            about twenty minutes. Three clients commissioned a second project after the first went live, and none
            of the seven systems has been switched off.</strong></p>
            <p>Most pages about automation quote industry averages from somebody else's report. The figures below
            are from projects IMADI Tech built and still supports. Where a number is missing, it is missing because
            it was never measured, not because it was disappointing.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">The projects</div><h2>Seven platforms, four countries</h2></div>
            <div style="overflow-x:auto;">
            <table style="width:100%;border-collapse:collapse;font-size:.97rem;">
                <thead><tr style="text-align:left;border-bottom:2px solid rgba(0,0,0,.12);">
                    <th style="padding:10px 12px;">Project</th><th style="padding:10px 12px;">Country</th>
                    <th style="padding:10px 12px;">Live since</th><th style="padding:10px 12px;">What was measured</th>
                </tr></thead>
                <tbody>{rows}</tbody>
            </table></div>
            <p style="margin-top:14px;color:var(--muted);font-size:.93rem;">Each project links to a full case study
            from the <a href="/work/">work page</a>.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">What the projects show</div><h2>Four things worth saying plainly</h2></div>
            <div class="grid two">{findings}</div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Method</div><h2>How these numbers were collected, and what they are not</h2></div>
            <p>Every figure comes from a project IMADI Tech built. Counts such as modules, tests, products and
            services are taken from the delivered systems. The time saving at ALICO and the pickup numbers at ReNaz
            were reported by those clients. Dates are the month each system went into daily use.</p>
            <p>This is not a study. Seven businesses in four countries is a small sample, the projects are not
            comparable to each other, and there is no control group. There are no revenue or conversion figures
            here because IMADI Tech does not have access to clients' sales data. Anyone quoting this page should
            quote it as the first-hand experience of one studio, which is what it is.</p>
            <p>Questions about any figure: <a href="/contact/">get in touch</a>.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">FAQ</div><h2>Common questions about these results</h2></div>
            <div class="faq-list">{_faq(RESULTS_FAQ)}</div>
        </section>
"""
    ld = [
        {"@type": "Article", "@id": SITE_URL + RESULTS_PATH + "#article",
         "headline": h1, "description": description, "datePublished": "2026-12-01",
         "dateModified": "2026-12-01", "author": {"@id": PERSON_ID}, "publisher": {"@id": ORG_ID},
         "isAccessibleForFree": True,
         "about": [{"@type": "Thing", "name": n} for n in
                   ("WhatsApp automation", "Business process automation", "Custom ERP software")],
         "mentions": [{"@type": "Thing", "name": n} for n in
                      ("WhatsApp Business Platform", "Pakistan", "United Kingdom", "Canada", "Kenya")]},
        {"@type": "FAQPage", "@id": SITE_URL + RESULTS_PATH + "#faq",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in RESULTS_FAQ]},
        breadcrumb([("Home", "/"), ("Results", RESULTS_PATH)]),
    ]
    write(RESULTS_PATH + "index.html", page(title, description, RESULTS_PATH, body, ld=ld))
    return RESULTS_PATH


# ---------------------------------------------------------------------------
# Press page. Two audiences: a journalist who needs the facts in one place
# without emailing for them, and an answer engine looking for an authoritative
# statement of who this company is. The "not connected to" paragraph is here
# because press coverage getting the name wrong is exactly how the confusion
# with the two similarly named companies spreads.
PRESS_PATH = "/press/"

PRESS_FACTS = [
    ("Founded", "May 2026, in Karachi, Pakistan"),
    ("Founder", "Maria Aziz, who designs and builds every project herself"),
    ("What it builds", "WhatsApp automation on Meta's official Business Platform, custom ERP and billing software, dashboards and SaaS platforms"),
    ("Client platforms live", "Seven, across Pakistan, the United Kingdom, Canada and Kenya"),
    ("Earliest still running", "May 2026"),
    ("Typical delivery", "Two to four weeks for a full WhatsApp build"),
    ("Website", "www.imadi.tech, which is the only one"),
    ("Press contact", "maria@imadi.tech"),
]

PRESS_TOPICS = [
    ("WhatsApp automation in practice",
     "What actually changes for a business when orders, claims or bookings move from manual chat to a system, "
     "based on seven live deployments rather than vendor material."),
    ("What automation costs, with real numbers",
     "Published price ranges for Pakistan, the UAE, the UK and Canada, and why the same build is quoted "
     "differently in each market."),
    ("Building software for clients abroad from Pakistan",
     "Delivering and supporting a UK accounting platform and a Canadian wholesale site remotely, including "
     "what goes wrong."),
    ("Being a solo technical founder",
     "One person doing architecture, build, deployment and support, and where that stops scaling."),
]


def press_page():
    facts = "".join(f"<tr><td style='padding:9px 12px;'><strong>{k}</strong></td>"
                    f"<td style='padding:9px 12px;'>{v}</td></tr>" for k, v in PRESS_FACTS)
    topics = "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in PRESS_TOPICS)
    title = "Press & Media Kit | IMADI Tech, Karachi"
    description = ("Facts, boilerplate, founder background and contact details for journalists writing about "
                   "IMADI Tech or Maria Aziz, plus the topics she can comment on.")
    h1 = "Press and media kit"
    body = f"""
        <section class="wrap page-hero">
            <div class="eyebrow">For journalists and researchers</div>
            <h1>{e(h1)}</h1>
            <p>Everything here can be quoted without asking first. If you need something that is not on this page,
            or you want to check a figure before you publish it, email <a href="mailto:maria@imadi.tech">maria@imadi.tech</a>
            and you will get an answer the same day.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">The facts</div><h2>IMADI Tech at a glance</h2></div>
            <div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:.97rem;">
            <tbody>{facts}</tbody></table></div>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Boilerplate</div><h2>Copy this</h2></div>
            <p><strong>Short:</strong> IMADI Tech is an automation studio in Karachi, founded by Maria Aziz in
            May 2026, which builds WhatsApp automation and custom business software for clients in Pakistan,
            the UK, Canada and Kenya.</p>
            <p><strong>Longer:</strong> IMADI Tech works with businesses that already run on WhatsApp &mdash;
            wholesalers taking orders in chat, logistics firms handling claims, companies whose branches report
            by phone &mdash; and turns that daily chat work into a system on Meta's official WhatsApp Business
            Platform, connected to an ERP, billing or dashboard. It was founded in Karachi in May 2026 by Maria
            Aziz, who designs and builds each project herself. Seven client platforms are live across four countries.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Important</div><h2>Which company this is</h2></div>
            <p><strong>IMADI Tech is a separate company from Imadi Technologies and from Imadi Innovations.</strong>
            The three have similar names and are regularly confused, including by search engines. IMADI Tech shares
            no ownership, staff, offices or products with either of them. Its only website is www.imadi.tech and its
            only contact details are maria@imadi.tech and WhatsApp +92 315 3205484.</p>
            <p>Products including DockiShip, eClinicAssist, LyncHR and PMO Karachi are not IMADI Tech products and
            were not built by Maria Aziz. The complete list of work by IMADI Tech is on the
            <a href="/work/">work page</a>. Please check there before attributing a project.</p>
        </section>

        <section class="wrap section">
            <div class="section-head"><div class="eyebrow">Available for comment</div><h2>Topics with first-hand data behind them</h2></div>
            <div class="grid two">{topics}</div>
            <p style="margin-top:18px;">Figures from seven live projects, with the method and the limits stated, are on the
            <a href="{PRESS_PATH and RESULTS_PATH}">results page</a>.</p>
        </section>
"""
    ld = [
        {"@type": "WebPage", "@id": SITE_URL + PRESS_PATH + "#page", "name": title,
         "description": description, "about": {"@id": ORG_ID}, "isPartOf": {"@id": WEBSITE_ID},
         "mainEntity": {"@id": ORG_ID}},
        breadcrumb([("Home", "/"), ("Press", PRESS_PATH)]),
    ]
    write(PRESS_PATH + "index.html", page(title, description, PRESS_PATH, body, ld=ld))
    return PRESS_PATH
