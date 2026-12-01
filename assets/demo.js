/* IMADI Tech — interactive WhatsApp + dashboard demo.
 *
 * Scripted, not a live chat: it replays one of three real conversation shapes
 * and shows the row each one creates in the dashboard. Every instance is
 * initialised from its own [data-imadi-demo] element, so a page may carry more
 * than one without the two clashing.
 *
 * Honesty rules baked in: the panel is labelled a demo, the figures shown are
 * the ones already published on /whatsapp-automation-results/, and no client
 * name appears that is not already public on the site.
 */
(function () {
    'use strict';

    var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    /* Each script: the buttons offered, then the turns. `d` is the delay before
     * the turn lands, in ms; `typing` shows the three-dot indicator first. */
    var SCRIPTS = {
        price: {
            label: 'Ask for a price',
            first: 'Hi, do you have the 6-seater dining table? How much?',
            turns: [
                { who: 'bot', text: 'Hi! Yes — the 6-seater is in stock in walnut and oak.', d: 700, typing: true },
                { who: 'bot', text: 'Walnut: PKR 148,000\nOak: PKR 132,000\nBoth include delivery in Karachi.', d: 1100, typing: true },
                { who: 'bot', text: 'Want me to send the photos and a written quotation?', d: 900, typing: true },
                { who: 'me', text: 'Yes please, walnut', d: 1400 },
                { who: 'bot', text: 'Done — quotation QT-2291 is on its way. One of the team will confirm the delivery date within the hour.', d: 900, typing: true }
            ],
            row: {
                ref: 'QT-2291', kind: 'Quotation',
                detail: '6-seater dining table · walnut',
                value: 'PKR 148,000', status: 'Quoted', tone: 'amber'
            }
        },
        reorder: {
            label: 'Place a repeat order',
            first: 'Same as last month please',
            turns: [
                { who: 'bot', text: 'Welcome back. Your last order was:', d: 700, typing: true },
                { who: 'bot', text: '12 × 500ml · 6 × 1L · 4 × concentrate\nTotal: PKR 24,600', d: 1000, typing: true },
                { who: 'bot', text: 'Repeat it as-is, or change the quantities?', d: 800, typing: true },
                { who: 'me', text: 'Repeat it, but make the 1L eight', d: 1500 },
                { who: 'bot', text: 'Updated. 12 × 500ml · 8 × 1L · 4 × concentrate — PKR 27,400. Order SO-4417 is in. Delivery Thursday.', d: 1000, typing: true }
            ],
            row: {
                ref: 'SO-4417', kind: 'Order',
                detail: '3 lines · repeat, 1 quantity changed',
                value: 'PKR 27,400', status: 'Confirmed', tone: 'green'
            }
        },
        human: {
            label: 'Ask something it can’t answer',
            first: 'Can you do a custom size, 7ft x 3ft, and invoice my company?',
            turns: [
                { who: 'bot', text: 'Custom sizes and company invoicing both need a person — I don’t want to quote you wrong.', d: 800, typing: true },
                { who: 'bot', text: 'I’ve passed this to Maria with your measurements. She replies within working hours, usually inside an hour.', d: 1100, typing: true },
                { who: 'bot', text: 'Anything else I can get started while you wait?', d: 900, typing: true }
            ],
            row: {
                ref: 'LD-1180', kind: 'Needs a human',
                detail: 'Custom size 7ft × 3ft · company invoice',
                value: '—', status: 'Escalated', tone: 'violet'
            }
        }
    };

    var ORDER = ['price', 'reorder', 'human'];

    function el(tag, cls, text) {
        var n = document.createElement(tag);
        if (cls) { n.className = cls; }
        if (text !== undefined) { n.textContent = text; }
        return n;
    }

    function init(root) {
        if (root.getAttribute('data-ready') === '1') { return; }
        root.setAttribute('data-ready', '1');

        var chat = root.querySelector('[data-demo-chat]');
        var rows = root.querySelector('[data-demo-rows]');
        var empty = root.querySelector('[data-demo-empty]');
        var count = root.querySelector('[data-demo-count]');
        var picker = root.querySelector('[data-demo-picker]');
        var reset = root.querySelector('[data-demo-reset]');
        if (!chat || !rows || !picker) { return; }

        var timers = [];
        var running = false;
        var done = [];

        function clearTimers() {
            timers.forEach(clearTimeout);
            timers = [];
        }

        function after(ms, fn) {
            timers.push(setTimeout(fn, REDUCED ? 0 : ms));
        }

        function bubble(who, text) {
            var b = el('div', 'demo-msg demo-msg-' + who);
            text.split('\n').forEach(function (line, i) {
                if (i) { b.appendChild(el('br')); }
                b.appendChild(document.createTextNode(line));
            });
            chat.appendChild(b);
            chat.scrollTop = chat.scrollHeight;
            return b;
        }

        function typing() {
            var t = el('div', 'demo-msg demo-msg-bot demo-typing');
            t.setAttribute('aria-hidden', 'true');
            for (var i = 0; i < 3; i++) { t.appendChild(el('span')); }
            chat.appendChild(t);
            chat.scrollTop = chat.scrollHeight;
            return t;
        }

        function addRow(r) {
            if (empty) { empty.hidden = true; }
            var tr = el('div', 'demo-row');
            var ref = el('div', 'demo-row-ref');
            ref.appendChild(el('strong', null, r.ref));
            ref.appendChild(el('span', 'demo-row-kind', r.kind));
            tr.appendChild(ref);
            tr.appendChild(el('div', 'demo-row-detail', r.detail));
            tr.appendChild(el('div', 'demo-row-value', r.value));
            tr.appendChild(el('span', 'demo-pill demo-pill-' + r.tone, r.status));
            rows.insertBefore(tr, rows.firstChild);
            if (count) {
                count.textContent = String(rows.querySelectorAll('.demo-row').length);
            }
            /* Nudge the real lead event so the demo exercises the same path a
             * genuine click does — useful when checking GA4 is wired up. */
            try {
                window.dispatchEvent(new CustomEvent('imadi:demo-row', { detail: { ref: r.ref } }));
            } catch (e) { /* older browsers: nothing to do */ }
        }

        function setBusy(state) {
            running = state;
            Array.prototype.forEach.call(picker.querySelectorAll('button'), function (b) {
                b.disabled = state;
            });
        }

        function run(key) {
            var s = SCRIPTS[key];
            if (!s || running) { return; }
            clearTimers();
            setBusy(true);

            bubble('me', s.first);

            var t = 0;
            s.turns.forEach(function (turn) {
                t += turn.d;
                if (turn.typing) {
                    var showAt = t - 500 > 0 ? t - 500 : 0;
                    after(showAt, function () {
                        var ind = typing();
                        after(t - showAt, function () {
                            if (ind.parentNode) { ind.parentNode.removeChild(ind); }
                            bubble(turn.who, turn.text);
                        });
                    });
                } else {
                    after(t, function () { bubble(turn.who, turn.text); });
                }
            });

            after(t + 500, function () {
                addRow(s.row);
                if (done.indexOf(key) === -1) { done.push(key); }
                setBusy(false);
                markDone();
                if (reset) { reset.hidden = false; }
            });
        }

        function markDone() {
            Array.prototype.forEach.call(picker.querySelectorAll('button'), function (b) {
                var k = b.getAttribute('data-demo-run');
                if (done.indexOf(k) !== -1) { b.setAttribute('data-done', '1'); }
            });
        }

        function clearAll() {
            clearTimers();
            setBusy(false);
            chat.innerHTML = '';
            rows.innerHTML = '';
            done = [];
            if (empty) { empty.hidden = false; }
            if (count) { count.textContent = '0'; }
            if (reset) { reset.hidden = true; }
            Array.prototype.forEach.call(picker.querySelectorAll('button'), function (b) {
                b.removeAttribute('data-done');
            });
            picker.querySelector('button').focus();
        }

        ORDER.forEach(function (key) {
            var b = el('button', 'demo-pick');
            b.type = 'button';
            b.setAttribute('data-demo-run', key);
            b.textContent = SCRIPTS[key].label;
            b.addEventListener('click', function () { run(key); });
            picker.appendChild(b);
        });

        if (reset) {
            reset.hidden = true;
            reset.addEventListener('click', clearAll);
        }
    }

    function boot() {
        Array.prototype.forEach.call(document.querySelectorAll('[data-imadi-demo]'), init);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', boot);
    } else {
        boot();
    }
})();
