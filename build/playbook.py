"""The Sell by Chat playbook: an on-site page plus a downloadable PDF.

One source of content, two outputs. The page is what ranks and what other
sites link to; the PDF is what people keep and forward. Both are free and
ungated, because there is no mailing list behind an email form yet and a form
that collects addresses nobody sends anything to is worse than no form.

Every figure here is already published elsewhere on the site.
"""

PLAYBOOK_PATH = "/sell-by-chat-playbook/"
PDF_HREF = "/assets/media/imadi-sell-by-chat-playbook.pdf"

TITLE = "The Sell by Chat Playbook"
SUBTITLE = "Twelve things that decide whether a business selling on WhatsApp wins the enquiry or loses it"

INTRO = (
    "Most businesses selling on WhatsApp do not have a software problem. They have a "
    "response problem, a price-answering problem and a nobody-wrote-it-down problem. "
    "Every point below can be done by hand, today, with no tools and no budget. Automation "
    "is what you reach for when doing them by hand stops being possible — not instead of "
    "doing them."
)

# (number, heading, the point, the action to take today)
POINTS = [
    (1, "Answer inside five minutes, or accept that you are second",
     "A customer messaging you about a product is usually messaging two or three other "
     "businesses at the same time. The first useful reply sets the frame for the whole "
     "conversation, and the second one is comparing itself against the first. The gap "
     "between a five-minute reply and a two-hour reply is not politeness; it is who gets "
     "to define what a fair price looks like.",
     "For one week, write down the time each enquiry arrived and the time you replied. "
     "Do not change anything else. The gap is your real problem size."),

    (2, "Make your first message do three jobs",
     "A first reply that only says hello wastes the one moment you have the customer's "
     "full attention. It should confirm you have what they want, give a number or a range, "
     "and ask exactly one question. Three jobs, four lines. Anything longer gets skimmed.",
     "Write your first reply once, properly, and save it as a quick reply. You will send "
     "it a thousand times; it is worth twenty minutes."),

    (3, "Answer the price question",
     "“DM for price” loses sales. Customers read it as either expensive or "
     "disorganised, and a meaningful share never send the message. A range with a reason "
     "attached — “PKR 132,000 to 148,000 depending on the wood” — "
     "qualifies the serious buyers and filters the rest without a conversation.",
     "Pick your five most-asked-about products and publish a range for each, with what "
     "moves it. Not a single price if you genuinely cannot give one; a range."),

    (4, "Have one catalogue, in one place, that is actually current",
     "The most common cause of a lost sale in chat is not a slow reply — it is quoting "
     "a price that turns out to be wrong, then correcting it. One correction costs more "
     "trust than ten minutes of delay. If your real prices live in three files that "
     "disagree, or in one person's head, that is the first thing to fix, with or without "
     "software.",
     "Make one file today. One row per product: name, pack or size, current price, in "
     "stock yes or no. Everyone quotes from that file and nowhere else."),

    (5, "Qualify with two questions, not seven",
     "Every question you ask before giving value costs you replies. Two questions are "
     "almost always enough to know whether someone is real: what they need it for, and "
     "when. Budget and quantity come out naturally once the conversation is moving. A "
     "seven-question form in chat reads like an interrogation and gets abandoned.",
     "Cut your qualifying questions down to two. Ask the rest after you have given them "
     "something useful."),

    (6, "Put the quotation in writing, with a reference number",
     "A price typed into a chat bubble is forgettable and arguable. The same price as a "
     "short written quotation with a reference number is a document the customer can show "
     "someone else, and that is often who actually decides. The reference number matters "
     "more than it looks: it gives both sides something to say instead of “the one "
     "you sent me”.",
     "Create a one-page quotation layout with a reference number, the items, the total "
     "and how long the price holds. Send it as a PDF, not as text."),

    (7, "Follow up three times, then stop",
     "Most businesses follow up once, or never. Most sales that go quiet are not refusals "
     "— they are people who got busy. Three follow-ups, spaced out, each adding "
     "something rather than repeating the question, recovers a real share of them. The "
     "fourth annoys people, and the discipline of stopping is part of the system.",
     "Decide your three follow-ups now: roughly a day, three days and a week. Write what "
     "each one says. Each must add something — a photo, a stock update, a deadline "
     "that is true."),

    (8, "Know exactly where a conversation goes when you cannot answer it",
     "Every chat eventually hits something that needs judgement: a custom size, a credit "
     "request, a complaint. Without a named person and a time, those conversations simply "
     "stop, and the customer reads the silence as a no. This is the single most common "
     "dead end in a business selling by chat, and it costs more than any pricing mistake.",
     "Name one person who picks up the hard ones, on which phone, within how long. Tell "
     "the customer that time. Then keep it."),

    (9, "Write every enquiry down somewhere that is not the chat",
     "WhatsApp is a conversation, not a record. Scrolling back through chats to work out "
     "who asked for what is the hidden tax on selling this way, and it gets heavier every "
     "month. A spreadsheet with six columns — date, name, number, what they wanted, "
     "status, next action — is enough for a long time.",
     "Start the sheet today, even with one row. The businesses that later get the most "
     "out of automation are the ones that already had this."),

    (10, "Measure four numbers, not fourteen",
     "Enquiries received, average reply time, quotations sent, orders won. Four numbers, "
     "counted weekly, tell you almost everything about a chat-based sales process. "
     "Dashboards with forty metrics get built and then ignored; four numbers written in "
     "the same place every Friday get used.",
     "Count those four for last week. It will take fifteen minutes and it is the baseline "
     "everything else gets judged against."),

    (11, "Do not automate judgement, trust, or an apology",
     "Automate the repetitive: the first reply, the catalogue, the price lookup, the "
     "follow-up reminder, writing the enquiry down. Keep the human on anything involving "
     "a decision, a complaint, a negotiation or an apology. An automated apology is worse "
     "than a late one, and a bot negotiating a discount will either lose you margin or "
     "lose you the customer.",
     "List what you do in a day, then mark each line “repetitive” or "
     "“judgement”. Only the first column is a candidate for automation."),

    (12, "Spend twenty minutes a week on the system itself",
     "The reason automation quietly stops being used is almost never the software — "
     "it is that nobody looks at it. Twenty minutes a week: read the enquiries you lost, "
     "fix one answer, update one price. Across nine live platforms built by IMADI Tech, "
     "the ones still in daily use are the ones where somebody looks every week.",
     "Put it in the calendar now, same time every week, with a name against it."),
]

CLOSING_HEAD = "What this looks like once it is automated"
CLOSING = (
    "Points 1, 2, 3, 4, 6, 7 and 9 are all mechanical. They are the same work every time, "
    "which is exactly what software is for: an assistant on your WhatsApp number that "
    "replies instantly, quotes from one current price list, sends the written quotation, "
    "chases the quiet enquiries on a schedule and writes every lead into one dashboard. "
    "Points 5, 8, 10, 11 and 12 stay yours, and they are the ones that decide whether any "
    "of it works."
)

FOOTER_FACTS = (
    "IMADI Tech is the automation studio of Maria Aziz, in Karachi, Pakistan. Nine client "
    "platforms built since May 2026 are live in Pakistan, the United Kingdom, Canada, "
    "Kenya and the United States. On one of them, a client's daily manual work fell from about two hours to about "
    "twenty minutes. Three clients commissioned a second project after the first went live. "
    "None of the nine has been switched off."
)


# --------------------------------------------------------------- RENDERING ---
import html as _html

from generate import page, write, SITE_URL, ORG_ID, PERSON_ID, WEBSITE_ID
from seo_pages import WA_MARIA, breadcrumb


def e(s):
    return _html.escape(str(s), quote=True)


def _points_html():
    out = []
    for n, head, body, action in POINTS:
        out.append(f'''
            <article class="pb-point" id="point-{n}">
                <div class="pb-num" aria-hidden="true">{n}</div>
                <div>
                    <h3>{e(head)}</h3>
                    <p>{e(body)}</p>
                    <p class="pb-action"><strong>Do this today:</strong> {e(action)}</p>
                </div>
            </article>''')
    return "".join(out)


def _contents_html():
    return "".join(
        f'<li><a href="#point-{n}">{e(head)}</a></li>' for n, head, _b, _a in POINTS)


def playbook_page():
    body = f'''
        <section class="wrap page-hero">
            <div class="eyebrow">Free playbook &middot; No email required</div>
            <h1>{e(TITLE)}</h1>
            <p><strong>{e(SUBTITLE)}</strong></p>
            <p>{e(INTRO)}</p>
            <p style="margin-top:22px;">
                <a class="btn btn-primary" href="{PDF_HREF}" download>Download the PDF</a>
                <a class="btn" href="{WA_MARIA}" target="_blank" rel="noopener">Ask about your own setup</a>
            </p>
        </section>

        <section class="wrap section" style="padding-top:4px;" aria-labelledby="pb-contents">
            <div class="card">
                <h2 id="pb-contents" style="margin-top:0;font-size:1.05rem;">The twelve points</h2>
                <ol class="pb-contents">{_contents_html()}</ol>
            </div>
        </section>

        <section class="wrap section" style="padding-top:8px;">
            <div class="pb-points">{_points_html()}</div>
        </section>

        <section class="wrap section" style="padding-top:0;" aria-labelledby="pb-auto">
            <div class="card">
                <h2 id="pb-auto" style="margin-top:0;">{e(CLOSING_HEAD)}</h2>
                <p>{e(CLOSING)}</p>
                <p style="margin-bottom:0;">
                    See <a href="/whatsapp-automation/">how the system works</a>,
                    the <a href="/whatsapp-automation-results/">measured results from nine live builds</a>,
                    or <a href="{WA_MARIA}" target="_blank" rel="noopener">message IMADI Tech on WhatsApp</a>.
                </p>
            </div>
        </section>

        <section class="wrap section" style="padding-top:0;">
            <p class="demo-note" style="margin:0;">
                Written by <a href="/about/">Maria Aziz</a>, founder of IMADI Tech.
                Free to share, quote and print, with a link back.
                <a href="{PDF_HREF}" download>PDF version</a>.
            </p>
        </section>
'''
    ld = [
        {"@type": "HowTo", "@id": SITE_URL + PLAYBOOK_PATH + "#howto",
         "name": TITLE, "description": SUBTITLE,
         "inLanguage": "en", "author": {"@id": PERSON_ID}, "publisher": {"@id": ORG_ID},
         "url": SITE_URL + PLAYBOOK_PATH,
         "step": [{"@type": "HowToStep", "position": n, "name": head, "text": body,
                   "url": SITE_URL + PLAYBOOK_PATH + f"#point-{n}"}
                  for n, head, body, _a in POINTS]},
        {"@type": "CreativeWork", "@id": SITE_URL + PDF_HREF + "#pdf",
         "name": TITLE + " (PDF)", "encodingFormat": "application/pdf",
         "url": SITE_URL + PDF_HREF, "author": {"@id": PERSON_ID},
         "publisher": {"@id": ORG_ID}, "isAccessibleForFree": True,
         "about": {"@id": SITE_URL + PLAYBOOK_PATH + "#howto"}},
        breadcrumb([("Home", "/"), ("Sell by Chat Playbook", PLAYBOOK_PATH)]),
    ]
    write(PLAYBOOK_PATH + "index.html", page(
        "The Sell by Chat Playbook | IMADI Tech",
        "Twelve things that decide whether a business selling on WhatsApp wins the enquiry: "
        "reply speed, answering price, one catalogue, and when to stop following up.",
        PLAYBOOK_PATH, body, ld=ld))
    return PLAYBOOK_PATH
