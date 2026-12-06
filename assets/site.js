// Shared behavior for every page: footer year, theme toggle, cursor spotlight.
(function () {
    var yearEl = document.getElementById('year');
    if (yearEl) yearEl.textContent = new Date().getFullYear();

    var root = document.documentElement;
    var toggle = document.getElementById('themeToggle');
    if (toggle) {
        toggle.addEventListener('click', function () {
            var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
            root.setAttribute('data-theme', next);
            try { localStorage.setItem('theme', next); } catch (e) { }
        });
    }



    // Analytics-ready events: connect a real Google Tag Manager / Google Ads ID before launch.
    window.dataLayer = window.dataLayer || [];
    function trackPortfolioEvent(name, detail) {
        var event = Object.assign({ page_path: location.pathname }, detail || {});
        // Send each conversion once through the Google tag API. Pushing a second
        // custom event with the same name can double-count it when GTM also has
        // a matching Custom Event trigger.
        if (typeof window.gtag === 'function') {
            window.gtag('event', name, event);
        } else {
            window.dataLayer.push(Object.assign({ event: name }, event));
        }
        window.dispatchEvent(new CustomEvent('imadi:conversion-event', { detail: Object.assign({ event: name }, event) }));
    }
    document.querySelectorAll('[data-track]').forEach(function (el) {
        el.addEventListener('click', function () {
            trackPortfolioEvent('portfolio_cta_click', { cta_name: el.getAttribute('data-track'), destination: el.getAttribute('href') || '' });
        });
    });

    // Every way someone can actually get in touch counts as a lead, whether or not
    // the link happens to carry data-track. generate_lead is GA4's own recommended
    // event name, so it can be marked as a key event in GA4 without renaming anything.
    function leadMethod(href) {
        if (/wa\.me|api\.whatsapp|web\.whatsapp/i.test(href)) return 'whatsapp';
        if (/^mailto:/i.test(href)) return 'email';
        if (/^tel:/i.test(href)) return 'phone';
        return '';
    }
    function sendLead(method, where) {
        var detail = { method: method, link_location: where };
        trackPortfolioEvent('generate_lead', detail);
    }
    document.addEventListener('click', function (ev) {
        var a = ev.target && ev.target.closest && ev.target.closest('a[href]');
        if (!a) return;
        var method = leadMethod(a.getAttribute('href') || '');
        if (!method) return;
        sendLead(method, a.getAttribute('data-track') || a.closest('section') && a.closest('section').id || 'body');
    }, true);

    // Project enquiry form: send to Marist's own API, not a third-party form relay.
    var ENQUIRY_API = 'https://marist-ai.onrender.com/api/contact/enquiry';
    var ENQUIRY_WHATSAPP = '923153205484';
    var enquiryForm = document.getElementById('projectEnquiryForm');
    if (enquiryForm) {
        var status = document.getElementById('enquiryStatus');
        var sendBtn = document.getElementById('enquirySend');
        var waBtn = document.getElementById('enquiryWhatsApp');
        function readEnquiry() {
            var values = new FormData(enquiryForm);
            var get = function (k, d) { return String(values.get(k) || d || '').trim(); };
            return { name: get('name'), email: get('email'), service: get('service'),
                budget: get('budget', 'Not specified'), message: get('message'), website: get('website') };
        }
        function enquiryText(v) {
            return ['Name: ' + v.name, 'Email: ' + v.email, 'Service: ' + v.service,
                'Budget: ' + v.budget, '', 'Project details:', v.message,
                '', 'Sent from the imadi.tech project enquiry form.'].join('\\n');
        }
        function say(text, ok) {
            if (!status) return;
            status.textContent = text;
            status.style.color = ok === false ? 'var(--red, #c0392b)' : '';
        }
        enquiryForm.addEventListener('submit', function (ev) {
            ev.preventDefault();
            if (!enquiryForm.reportValidity()) return;
            var v = readEnquiry();
            if (sendBtn) { sendBtn.disabled = true; sendBtn.setAttribute('aria-busy', 'true'); }
            say('Sending your enquiry securely…');
            fetch(ENQUIRY_API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(v) })
                .then(function (response) {
                    return response.json().catch(function () { return {}; }).then(function (data) {
                        if (!response.ok || !data.ok) throw new Error(data.detail || 'The enquiry could not be sent.');
                        return data;
                    });
                })
                .then(function () {
                    say('Thank you. Your enquiry has been received. I will get back to you soon.');
                    trackPortfolioEvent('generate_lead', { method: 'form', link_location: 'project_enquiry_form', service: v.service });
                    trackPortfolioEvent('project_enquiry_sent', { method: 'form', service: v.service });
                    enquiryForm.reset();
                })
                .catch(function () {
                    say('Sorry, the form could not send right now. Please use WhatsApp or email maria@imadi.tech.', false);
                })
                .then(function () {
                    if (sendBtn) { sendBtn.disabled = false; sendBtn.removeAttribute('aria-busy'); }
                });
        });
        if (waBtn) {
            waBtn.addEventListener('click', function () {
                if (!enquiryForm.reportValidity()) return;
                var v = readEnquiry();
                trackPortfolioEvent('generate_lead', { method: 'whatsapp', link_location: 'project_enquiry_form', service: v.service });
                trackPortfolioEvent('project_enquiry_whatsapp', { service: v.service });
                window.open('https://wa.me/' + ENQUIRY_WHATSAPP + '?text=' + encodeURIComponent('Hi Maria, I have a project enquiry.\\n\\n' + enquiryText(v)), '_blank', 'noopener');
            });
        }
    }

    var spot = document.getElementById('spotlight');
    var fine = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (spot && fine && !calm) {
        var raf = null, x = 0, y = 0;
        window.addEventListener('mousemove', function (e) {
            x = e.clientX; y = e.clientY;
            if (raf) return;
            raf = requestAnimationFrame(function () {
                spot.style.setProperty('--mx', x + 'px');
                spot.style.setProperty('--my', y + 'px');
                spot.classList.add('on');
                raf = null;
            });
        });
        document.addEventListener('mouseleave', function () { spot.classList.remove('on'); });
    }
})();
