"""The interactive WhatsApp + dashboard demo block.

One function, rendered on the homepage and on /whatsapp-automation/. The
behaviour lives in /assets/demo.js; the markup here is only the shell, so the
two instances stay in step automatically.

The block is labelled a demo in three places, because a convincing fake chat
that is not marked as one is a lie to the visitor.
"""

DEMO_SCRIPT = '    <script defer src="/assets/demo.js"></script>\n'


def demo_block(heading="Try it: the chat on the left, your dashboard on the right",
               intro=None):
    """Return the demo section's HTML.

    heading -- the section h2.
    intro   -- optional lead paragraph; a sensible default is used when omitted.
    """
    if intro is None:
        intro = ("Pick one of the three conversations below. The assistant answers the way it "
                 "does on a real build, and the row it creates lands in the dashboard your team "
                 "would work from. The awkward third option is the important one.")
    return f"""
        <section class="wrap section" id="demo" aria-labelledby="demo-h">
            <div class="section-head">
                <div class="eyebrow">Interactive demo</div>
                <h2 id="demo-h">{heading}</h2>
                <p class="section-intro">{intro}</p>
            </div>

            <div class="demo-wrap" data-imadi-demo>
                <div class="demo-panel">
                    <div class="demo-head">
                        <span class="demo-dot" aria-hidden="true"></span>
                        <div>
                            <h3>Your WhatsApp number</h3>
                            <p class="demo-sub">Demo conversation &mdash; not a live chat</p>
                        </div>
                    </div>
                    <div class="demo-chat" data-demo-chat role="log" aria-live="polite"
                         aria-label="Demo conversation"></div>
                    <div class="demo-picker" data-demo-picker aria-label="Choose a conversation to play"></div>
                </div>

                <div class="demo-panel">
                    <div class="demo-head">
                        <span class="demo-dot" aria-hidden="true"></span>
                        <div>
                            <h3>Your lead dashboard</h3>
                            <p class="demo-sub"><span data-demo-count>0</span> captured in this demo</p>
                        </div>
                    </div>
                    <div class="demo-rows" data-demo-rows aria-live="polite"
                         aria-label="Leads captured in the demo"></div>
                    <div class="demo-empty" data-demo-empty>
                        Nothing yet. Start a conversation on the left and it appears here.
                    </div>
                    <div class="demo-foot">
                        <span>Every enquiry lands in one place, with the chat behind it.</span>
                        <button type="button" class="demo-reset" data-demo-reset>Clear</button>
                    </div>
                </div>
            </div>

            <p class="demo-note">The conversations and figures above are illustrative. The real
            measured results from seven live builds &mdash; including what was never measured &mdash;
            are on the <a href="/whatsapp-automation-results/">results page</a>.</p>
        </section>
"""
