"""Build exypnosit.com pages. Usage: python3 -I build.py <site_dir>"""
import pathlib, re, sys

SITE = pathlib.Path(sys.argv[1])
FAV = "images/favicon.png"
TOUCH = "images/webimage.png"

# Free photos from Unsplash (Unsplash License: commercial use, no attribution required)
IMG_DESKS = "https://images.unsplash.com/photo-1782406747294-10dd7e3bec06?auto=format&fit=crop&w=2000&q=70"    # Madeline Liu
IMG_ROOM = "https://images.unsplash.com/photo-1676275774895-7fbba85dce94?auto=format&fit=crop&w=1100&h=1000&q=70"  # Walls.io
OG_IMG = "https://exypnosit.com/images/og-image.jpg"
IMG_CABLES = "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=2000&q=70"     # Taylor Vick

ICONS = {
    "desk": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/>',
    "headset": '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    "video": '<rect x="2" y="6" width="14" height="12" rx="1.5"/><path d="M16 10l6-3v10l-6-3"/>',
    "chart": '<path d="M3 20h18M6 20V11M11 20V5M16 20v-6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "team": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/><circle cx="17.5" cy="9" r="2.5"/><path d="M16 14.6c2.9.2 5 2.1 5 5.4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="1.5"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
}


def icon(name):
    return f'<span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24">{ICONS[name]}</svg></span>'


GA = """    <!-- Google Analytics (G-5HSP2FPER5, exypnosit@gmail.com). Loads only after consent: see js/consent.js -->
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('consent', 'default', {analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'});
    </script>
    <script src="js/consent.js" defer></script>"""

SCHEMA = """    <script type="application/ld+json">
    {"@context":"https://schema.org","@type":"ProfessionalService","name":"Exypnos IT","legalName":"Exypnos IT Ltd","foundingDate":"2022","url":"https://exypnosit.com/",
     "email":"info@exypnosit.com","logo":"https://exypnosit.com/images/logo.svg",
     "description":"1st line IT support, desk moves and workspace management, AV installation and enterprise IT consultancy.",
     "areaServed":[{"@type":"City","name":"London"},{"@type":"Country","name":"United Kingdom"},{"@type":"Place","name":"Europe"},{"@type":"Country","name":"Türkiye"},{"@type":"Country","name":"United States"},{"@type":"City","name":"Dubai"}],
     "knowsAbout":["1st line IT support","Desk moves","Workstation rollouts","AV installation","Azure","IT consultancy"]}
    </script>
"""


def head(title, desc, path, extra=""):
    url = "https://exypnosit.com/" + path
    return f"""<!DOCTYPE html>
<html lang="en-GB">

<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <link rel="canonical" href="{url}" />
    <meta property="og:type" content="website" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:site_name" content="Exypnos IT" />
    <meta property="og:image" content="{OG_IMG}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="Exypnos IT: IT support, desk moves and AV installation. Out of hours, for businesses in London, the UK, Europe, Türkiye, the US and Dubai." />
    <meta property="og:image:type" content="image/jpeg" />
    <meta name="twitter:card" content="summary_large_image" />
{GA}
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&amp;display=swap" onload="this.onload=null;this.rel='stylesheet'" />
    <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&amp;display=swap" /></noscript>
    <link rel="stylesheet" href="css/site.css" />
    <link rel="stylesheet" href="css/extra.css" />
    <link rel="icon" href="{FAV}" type="image/png" />
    <link rel="apple-touch-icon" href="{TOUCH}" />
{extra}</head>
"""


def header(current):
    def cur(k):
        return ' aria-current="page"' if k == current else ""
    return f"""
<body>
    <a class="skip" href="#main">Skip to content</a>
    <header class="site-header">
        <div class="wrap">
            <a class="brand" href="index.html"><img src="images/logo.svg" alt="Exypnos IT home" width="150" height="57" /></a>
            <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
            <nav class="nav" id="nav" aria-label="Main">
                <a href="work.html"{cur('work')}>Services</a>
                <a href="guides.html"{cur('guides')}>Guides</a>
                <a href="index.html#how">How we work</a>
                <a href="about.html"{cur('about')}>About</a>
                <a class="btn btn-tan" href="contact.html"{cur('contact')}>Get a free quote</a>
            </nav>
        </div>
    </header>
"""


CTA = f"""
        <section class="photo cta" style="background-image:url('{IMG_CABLES}')">
            <div class="wrap">
                <h2>Planning a move, an install or extra support?</h2>
                <p>Tell us what you need. We reply to every enquiry within one working day.</p>
                <a class="btn btn-tan" href="contact.html">Get a free quote</a>
            </div>
        </section>
"""

FOOTER = """
    <footer class="site-footer">
        <div class="wrap">
            <div class="cols">
                <div>
                    <img class="logo" src="images/logo.svg" alt="Exypnos IT" width="150" height="57" />
                    <p>Desk moves, 1st line IT support, AV installation and IT consultancy for businesses in London, the UK, Europe, Türkiye, the US and Dubai.</p>
                </div>
                <div>
                    <h2>Services</h2>
                    <ul>
                        <li><a href="desk-moves.html">Desk moves &amp; workspace management</a></li>
                        <li><a href="it-support.html">1st line IT support</a></li>
                        <li><a href="av-installation.html">AV installation</a></li>
                        <li><a href="it-consultancy.html">IT consultancy</a></li>
                        <li><a href="guides.html">Guides and advice</a></li>
                    </ul>
                </div>
                <div>
                    <h2>Contact</h2>
                    <ul>
                        <li><a href="about.html">About us</a></li>
                        <li><a href="mailto:info@exypnosit.com">info@exypnosit.com</a></li>
                        <li><a href="contact.html">Get a free quote</a></li>
                        <li><a href="privacy.html">Privacy notice</a></li>
                        <li><button type="button" class="linklike" data-cookie-settings>Cookie settings</button></li>
                    </ul>
                </div>
            </div>
            <p class="base"><span>&copy; <span id="yr">2026</span> Exypnos IT Ltd</span><span>Exypnos (<i lang="el">Έξυπνος</i>) is Greek for smart.</span></p>
            <p class="legal">Exypnos IT Ltd is registered in England and Wales, company number 14564114. Registered office: 71&ndash;75 Shelton Street, Covent Garden, London WC2H 9JQ.</p>
        </div>
    </footer>
    <script>
    (function () {
        var t = document.querySelector('.nav-toggle'), n = document.getElementById('nav');
        t.addEventListener('click', function () {
            var open = n.classList.toggle('open');
            t.setAttribute('aria-expanded', open ? 'true' : 'false');
        });
        document.getElementById('yr').textContent = new Date().getFullYear();
    })();
    </script>
"""


PHOTO_RE = re.compile(r"""<section class="photo ([^"]+)" style="background-image:url\('([^']+)'\)">""")


def photo_img(m):
    kind, url = m.group(1), m.group(2)
    base = re.sub(r'&w=\d+', '', url)
    srcset = ", ".join(f"{base}&w={w} {w}w" for w in (640, 1024, 1600, 2000))
    load = 'loading="lazy" decoding="async"' if "cta" in kind.split() else 'fetchpriority="high"'
    return (f'<section class="photo {kind}">\n            <img class="photo-bg" src="{base}&w=1600" '
            f'srcset="{srcset}" sizes="100vw" alt="" {load} />')


def page(body, title, desc, path, current, extra=""):
    html = head(title, desc, path, extra) + header(current) + body + FOOTER + "</body>\n\n</html>\n"
    return PHOTO_RE.sub(photo_img, html)


SERVICES = [
    ("desk", "Desk moves &amp; workspace management", "From a single workstation to an entire floor, planned so the working day carries on as normal.", "desk-moves.html"),
    ("headset", "1st line IT support", "Help desk cover that plugs into your existing IT team, including out of hours support.", "it-support.html"),
    ("video", "AV installation", "Displays, audio, video conferencing and room control for offices and meeting rooms.", "av-installation.html"),
    ("chart", "Enterprise IT consultancy", "Practical advice on system design, network optimisation and getting more from Azure.", "it-consultancy.html"),
]


def index():
    cards = "".join(f"""
                    <div class="card">
                        {icon(i)}
                        <h3>{t}</h3>
                        <p>{d}</p>
                        <a class="btn btn-outline" href="{href}">Find out more</a>
                    </div>""" for i, t, d, href in SERVICES)
    body = f"""
    <main id="main">
        <section class="photo hero" style="background-image:url('{IMG_DESKS}')">
            <div class="wrap">
                <p class="kicker">IT services across London, the UK, Europe, Türkiye, the US and Dubai</p>
                <h1>Office moves, IT support and AV, handled properly</h1>
                <p class="lede">We move desks and whole floors, install meeting room AV and provide out of hours 1st line support, planned so the working day carries on as normal.</p>
                <div class="actions">
                    <a class="btn btn-tan" href="contact.html">Get a free quote</a>
                    <a class="btn btn-ghost" href="work.html">Our services</a>
                </div>
            </div>
        </section>

        <div class="wrap">
            <div class="facts">
                <div class="fact">{icon('clock')}<div><h2>Out of hours cover</h2><p>1st line support for when your own team is offline.</p></div></div>
                <div class="fact">{icon('team')}<div><h2>Works with your IT team</h2><p>We fit around your people, tools and ticketing.</p></div></div>
                <div class="fact">{icon('mail')}<div><h2>Quick to respond</h2><p>Every enquiry gets a reply within one working day.</p></div></div>
            </div>
        </div>

        <section class="section">
            <div class="wrap">
                <div class="section-head">
                    <h2>What we do</h2>
                    <p>Four services from one team, so the people who move your desks also understand the systems on them.</p>
                </div>
                <div class="cards">{cards}
                </div>
            </div>
        </section>

        <section class="section section-mist">
            <div class="wrap split">
                <img src="{IMG_ROOM}" alt="A team on a video call in a meeting room with a wall-mounted screen" loading="lazy" width="1100" height="1000" />
                <div>
                    <h2>Why businesses use us</h2>
                    <p class="intro">We work in enterprise environments, so we plan carefully and leave things working.</p>
                    <ul class="ticks">
                        <li>{icon('check')}<div><h3>Minimal disruption</h3><p>Moves and installs are planned around your working hours, so your team arrives to desks and rooms that work.</p></div></li>
                        <li>{icon('check')}<div><h3>Part of your team</h3><p>We work with your own IT team and ticketing rather than replacing it, extending your cover without extra headcount.</p></div></li>
                        <li>{icon('check')}<div><h3>Enterprise background</h3><p>Our experience is in enterprise IT: end user support, networks, Azure and meeting room AV.</p></div></li>
                    </ul>
                </div>
            </div>
        </section>

        <section class="section" id="how">
            <div class="wrap">
                <div class="section-head">
                    <h2>How a project runs</h2>
                    <p>The same four steps whether it's one desk or a whole floor.</p>
                </div>
                <ol class="steps">
                    <li><h3>Tell us what you need</h3><p>Send a short description of the move, install or support you're after.</p></li>
                    <li><h3>We scope it</h3><p>We confirm the details, timings and access, then send a clear quote.</p></li>
                    <li><h3>We deliver</h3><p>The work is done to plan, out of hours where needed, with minimal disruption.</p></li>
                    <li><h3>We stay on hand</h3><p>1st line support and fixes once everything is in place.</p></li>
                </ol>
            </div>
        </section>
{CTA}    </main>
"""
    return page(body, "Exypnos IT | IT Support, Desk Moves & AV | London, UK & International",
                "Exypnos IT provides out of hours 1st line IT support, desk moves, AV installation and IT consultancy for businesses in London, the UK, Europe, Türkiye, the US and Dubai. Get a free quote.",
                "", "home", SCHEMA)


def work():
    def block(id_, ic, title, intro, items, link, more):
        lis = "\n".join(f"                            <li>{i}</li>" for i in items)
        return f"""
                <section class="detail" id="{id_}">
                    {icon(ic)}
                    <h2>{title}</h2>
                    <div>
                        <p class="intro">{intro}</p>
                        <ul>
{lis}
                        </ul>
                        <div class="detail-links"><a class="btn btn-outline" href="{more[0]}">{more[1]}</a> <a href="contact.html">{link}</a></div>
                    </div>
                </section>"""

    blocks = "".join([
        block("desk-moves", "desk", "Desk moves &amp; workspace management",
              "Growing, restructuring or refreshing your office? We move workstations from a single desk to an entire floor, organised and professional, with minimal disruption to your business.",
              ["Single workstation moves through to whole floors", "Workstation rollouts and refreshes",
               "Disconnection, moving and reconnection of equipment",
               "Workplace management to get more from your enterprise technology"],
              "Ask about a desk move", ("desk-moves.html", "More about desk moves")),
        block("support", "headset", "1st line IT support &amp; ticket management",
              "Support that integrates with your own IT team to improve coverage, so your employees get help when they need it and your team can focus on bigger work.",
              ["Out of hours 1st line support", "Ticket management", "Emergency support",
               "Ongoing maintenance and monitoring"],
              "Ask about 1st line support", ("it-support.html", "More about IT support")),
        block("av", "video", "AV installation",
              "End to end audiovisual installation for offices, meeting rooms and collaboration spaces, set up for clear communication and hybrid working.",
              ["Displays and screens", "Audio systems", "Video conferencing", "Room control integrations"],
              "Ask for an AV quote", ("av-installation.html", "More about AV installation")),
        block("consultancy", "chart", "Enterprise IT consultancy",
              "Not sure where to start with improving your IT? We learn how your business works and recommend practical ways to make it more efficient, reliable and secure.",
              ["System design and implementation", "Network optimisation", "Azure utilisation",
               "Recommendations on efficiency, reliability and security"],
              "Book a free consultation", ("it-consultancy.html", "More about IT consultancy")),
    ])
    body = f"""
    <main id="main">
        <section class="photo page-head" style="background-image:url('{IMG_DESKS}')">
            <div class="wrap">
                <h1>Our IT services</h1>
                <p>Desk moves, 1st line support, AV installation and IT consultancy for businesses in London, the UK, Europe, Türkiye, the US and Dubai.</p>
            </div>
        </section>
        <div class="wrap">{blocks}
        </div>
{CTA}    </main>
"""
    return page(body, "IT Services: 1st Line Support, Desk Moves, AV & Consultancy | Exypnos IT",
                "Desk moves and workspace management, 1st line IT support and ticket management, enterprise IT consultations and AV installation. Covering London, the UK, Europe, Türkiye, the US and Dubai.",
                "work.html", "work")


def contact():
    body = f"""
    <main id="main">
        <section class="photo page-head" style="background-image:url('{IMG_CABLES}')">
            <div class="wrap">
                <h1>Get a free quote</h1>
                <p>Tell us about the move, install or support you need. We reply within one working day.</p>
            </div>
        </section>
        <div class="section-mist"><div class="wrap contact">
            <div>
                <h2>What happens next</h2>
                <ol>
                    <li>We read your enquiry and check we can help.</li>
                    <li>We reply within one working day, usually with a few questions.</li>
                    <li>We agree the scope and timings, then send a clear quote.</li>
                </ol>
                <dl>
                    <dt>Email</dt>
                    <dd><a href="mailto:info@exypnosit.com?subject=Website%20Enquiry">info@exypnosit.com</a></dd>
                    <dt>Coverage</dt>
                    <dd>London, the UK, Europe, Türkiye, the US and Dubai</dd>
                </dl>
            </div>
            <div class="form-card">
                <form id="email-form" action="https://formsubmit.co/info@exypnosit.com" method="POST">
                    <input type="hidden" name="_subject" value="New website enquiry - exypnosit.com" />
                    <input type="hidden" name="_template" value="table" />
                    <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
                    <div class="row-2">
                        <div class="field"><label for="name">Name</label><input id="name" name="name" type="text" maxlength="256" required autocomplete="name" /></div>
                        <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" maxlength="256" required autocomplete="email" /></div>
                    </div>
                    <div class="row-2">
                        <div class="field"><label for="company">Company</label><input id="company" name="company" type="text" maxlength="256" autocomplete="organization" /></div>
                        <div class="field"><label for="phone">Phone <span class="opt">(optional)</span></label><input id="phone" name="phone" type="tel" maxlength="40" autocomplete="tel" /></div>
                    </div>
                    <div class="field">
                        <label for="service">Service</label>
                        <select id="service" name="service">
                            <option>1st line IT support</option>
                            <option>Desk moves &amp; workspace management</option>
                            <option>AV installation</option>
                            <option>Enterprise IT consultation</option>
                            <option>Something else</option>
                        </select>
                    </div>
                    <div class="field"><label for="message">How can we help?</label><textarea id="message" name="message" maxlength="5000" required></textarea></div>
                    <button class="btn" type="submit">Send enquiry</button>
                    <p class="form-note">We use these details only to reply to your enquiry. See our <a href="privacy.html">privacy notice</a>.</p>
                </form>
                <div class="form-msg ok" id="form-done" hidden role="status">
                    <p><strong>Enquiry sent.</strong> We'll reply within one working day.</p>
                </div>
                <div class="form-msg err" id="form-fail" hidden role="alert">
                    <p>Your enquiry couldn't be sent. Please email <a href="mailto:info@exypnosit.com">info@exypnosit.com</a> instead.</p>
                </div>
            </div>
        </div></div>
    </main>
    <script>
    document.getElementById('email-form').addEventListener('submit', function (e) {{
        e.preventDefault();
        var f = this, btn = f.querySelector('[type=submit]'), fail = document.getElementById('form-fail');
        btn.disabled = true; btn.textContent = 'Sending...'; fail.hidden = true;
        fetch('https://formsubmit.co/ajax/info@exypnosit.com', {{method: 'POST', headers: {{'Accept': 'application/json'}}, body: new FormData(f)}})
          .then(function (r) {{ if (!r.ok) throw r; return r.json(); }})
          .then(function (d) {{ if (String(d.success) !== 'true') throw d;
                               f.hidden = true; document.getElementById('form-done').hidden = false;
                               if (window.gtag) gtag('event', 'generate_lead'); }})
          .catch(function () {{ btn.disabled = false; btn.textContent = 'Send enquiry'; fail.hidden = false; }});
    }});
    </script>
"""
    return page(body, "Contact Exypnos IT | Request a Free IT Support Quote",
                "Contact Exypnos IT about 1st line IT support, desk moves, AV installation or IT consultancy in London, the UK, Europe, Türkiye, the US and Dubai. We reply within one working day.",
                "contact.html", "contact")


def privacy():
    body = f"""
    <main id="main">
        <section class="photo page-head" style="background-image:url('{IMG_DESKS}')">
            <div class="wrap">
                <h1>Privacy notice</h1>
                <p>What we collect through this website, why, and the choices you have.</p>
            </div>
        </section>
        <div class="wrap">
            <article class="prose">
                <p class="updated">Last updated 5 December 2026</p>

                <h2 id="who">Who we are</h2>
                <p>This website is run by Exypnos IT Ltd, a company registered in England and Wales (number 14564114) with its registered office at 71&ndash;75 Shelton Street, Covent Garden, London WC2H 9JQ. We decide how the personal information collected here is used. If you have any questions about this notice or your information, email <a href="mailto:info@exypnosit.com">info@exypnosit.com</a>.</p>

                <h2 id="enquiries">Enquiries you send us</h2>
                <p>When you use our contact form or email us, we receive your name, email address, company, phone number (if you give it), the service you're interested in and your message.</p>
                <p>We use this only to reply to your enquiry, prepare a quote and, if you go ahead, arrange the work. We rely on our legitimate interest in responding to people who contact us, and on taking steps you've asked for before entering into a contract. We don't use your details for marketing and we don't sell them.</p>
                <p>We keep enquiry emails for as long as we need them to deal with your enquiry and any work that follows, then delete them.</p>

                <h2 id="cookies">Cookies and analytics</h2>
                <p>With your permission, we use Google Analytics to see how many people visit the site, which pages they look at and roughly where they're from. This helps us improve the site. Google Analytics only loads if you click Accept on the cookie bar. If you decline, no analytics cookies are set.</p>
                <table>
                    <thead><tr><th scope="col">Name</th><th scope="col">Purpose</th><th scope="col">How long</th></tr></thead>
                    <tbody>
                        <tr><td>exy-consent</td><td>Remembers whether you accepted or declined analytics. Stored in your browser, not sent to us.</td><td>Until you clear your browser data</td></tr>
                        <tr><td>_ga</td><td>Google Analytics: tells visits from the same browser apart. Only set if you accept.</td><td>2 years</td></tr>
                        <tr><td>_ga_5HSP2FPER5</td><td>Google Analytics: keeps track of the current visit. Only set if you accept.</td><td>2 years</td></tr>
                    </tbody>
                </table>
                <p>You can change your choice at any time with <button type="button" class="btn-text" data-cookie-settings>Cookie settings</button>, which is also in the footer of every page.</p>

                <h2 id="others">Services we use</h2>
                <p>These providers handle information on our behalf so the site and our email work:</p>
                <ul>
                    <li><strong>FormSubmit</strong> passes contact form messages to our inbox.</li>
                    <li><strong>Microsoft 365</strong> hosts our email.</li>
                    <li><strong>GitHub Pages</strong> hosts this website. Like any web host, it records technical details such as IP addresses to deliver and secure the site.</li>
                    <li><strong>Google Fonts</strong> and <strong>Unsplash</strong> supply the site's typeface and photos. Your browser requests these from them directly, which shares your IP address with them.</li>
                    <li><strong>Google Analytics</strong>, only if you accept analytics cookies.</li>
                </ul>
                <p>Some of these providers are based in, or store data in, the United States. Where information leaves the UK, it's protected by the safeguards UK data protection law requires, such as the UK Extension to the EU–US Data Privacy Framework or standard contractual clauses.</p>

                <h2 id="rights">Your rights</h2>
                <p>You can ask us for a copy of the information we hold about you, and ask us to correct it, delete it, or stop or limit using it. Email <a href="mailto:info@exypnosit.com">info@exypnosit.com</a> and we'll respond within one month.</p>
                <p>If you're unhappy with how we've handled your information, please tell us first so we can put it right. You can also complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk/make-a-complaint</a>.</p>
            </article>
        </div>
    </main>
"""
    return page(body, "Privacy Notice | Exypnos IT",
                "How Exypnos IT handles personal information from website enquiries, and how we use cookies and Google Analytics.",
                "privacy.html", "privacy")


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from services_content import SERVICE_PAGES, COVER

import json
from guides_content import GUIDES, PUBLISHED


def breadcrumbs(items):
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": "https://exypnosit.com/" + u}
        for i, (n, u) in enumerate([("Home", "")] + items)]}, ensure_ascii=False)


def guide_page(g):
    sections = "".join(f"""
                <h2>{h}</h2>{body}""" for h, body in g["sections"])
    faq = "".join(f"""
                    <div class="faq-item"><h3>{q}</h3><p>{a}</p></div>""" for q, a in g["faq"])
    others = "".join(f"""
                    <li><a href="{o['slug']}">{o['h1']}</a></li>""" for o in GUIDES if o is not g)
    url = "https://exypnosit.com/" + g["slug"]
    article = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": g["h1"],
        "description": g["desc"], "url": url, "mainEntityOfPage": url, "image": OG_IMG,
        "datePublished": PUBLISHED, "dateModified": PUBLISHED,
        "author": {"@type": "Organization", "name": "Exypnos IT", "url": "https://exypnosit.com/"},
        "publisher": {"@type": "Organization", "name": "Exypnos IT", "url": "https://exypnosit.com/",
                      "logo": {"@type": "ImageObject", "url": "https://exypnosit.com/images/logo.svg"}}}, ensure_ascii=False)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}, ensure_ascii=False)
    schema = ('    <script type="application/ld+json">' + article + '</script>\n'
              '    <script type="application/ld+json">' + faq_ld + '</script>\n'
              '    <script type="application/ld+json">' + breadcrumbs([("Guides", "guides.html"), (g["short"], g["slug"])]) + '</script>\n')
    body = f"""
    <main id="main">
        <section class="photo page-head page-head-slim" style="background-image:url('{IMG_DESKS}')">
            <div class="wrap">
                <p class="crumbs"><a href="guides.html">Guides</a></p>
                <h1>{g['h1']}</h1>
            </div>
        </section>
        <div class="wrap">
            <article class="prose guide">
                <p class="updated">Updated <time datetime="{PUBLISHED}">5 December 2026</time> by Exypnos IT</p>
                <div class="answer">
                    <h2>The short answer</h2>
                    <p>{g['answer']}</p>
                </div>{sections}

                <h2>Common questions</h2>
                <div class="faq">{faq}
                </div>

                <div class="guide-cta">
                    <h2>Need help with this?</h2>
                    <p>We provide <a href="{g['service']}">{g['service_name']}</a> for businesses in {COVER}.</p>
                    <a class="btn btn-tan" href="contact.html">Get a free quote</a>
                </div>

                <h2>More guides</h2>
                <ul class="more-guides">{others}
                </ul>
            </article>
        </div>
    </main>
"""
    return page(body, g["title"], g["desc"], g["slug"], "guides", schema)


def guides_index():
    items = "".join(f"""
                    <a class="guide-card" href="{g['slug']}">
                        <h2>{g['h1']}</h2>
                        <p>{g['answer'].split('. ')[0].rstrip('.')}.</p>
                        <span class="more">Read the guide</span>
                    </a>""" for g in GUIDES)
    lst = json.dumps({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": "https://exypnosit.com/" + g["slug"], "name": g["h1"]}
        for i, g in enumerate(GUIDES)]}, ensure_ascii=False)
    body = f"""
    <main id="main">
        <section class="photo page-head" style="background-image:url('{IMG_DESKS}')">
            <div class="wrap">
                <h1>Guides and advice</h1>
                <p>Straight answers to common questions about office moves, meeting room AV, IT support and Azure.</p>
            </div>
        </section>
        <div class="section">
            <div class="wrap guide-grid">{items}
            </div>
        </div>
{CTA}    </main>
"""
    return page(body, "IT Guides and Advice for Businesses | Exypnos IT",
                "Practical guides from Exypnos IT on office move IT checklists, meeting room AV, 1st line and out of hours IT support, and reducing Azure costs.",
                "guides.html", "guides", '    <script type="application/ld+json">' + lst + '</script>\n')

IMG_ROOM_WIDE = "https://images.unsplash.com/photo-1676275774895-7fbba85dce94?auto=format&fit=crop&w=2000&q=70"  # Walls.io
HEAD_IMG = {"desks": IMG_DESKS, "cables": IMG_CABLES, "room": IMG_ROOM_WIDE}


def service_page(sp):
    included = "".join(f"""
                        <li>{icon('check')}<div><h3>{t}</h3><p>{d}</p></div></li>""" for t, d in sp["included"])
    steps = "".join(f"""
                    <li><h3>{t}</h3><p>{d}</p></li>""" for t, d in sp["steps"])
    faq = "".join(f"""
                    <div class="faq-item"><h3>{q}</h3><p>{a}</p></div>""" for q, a in sp["faq"])
    others = "".join(f"""
                    <a class="related-link" href="{o['slug']}">{icon(o['icon'])}<span>{o['name']}</span></a>""" for o in SERVICE_PAGES if o is not sp)
    intro = "".join(f"\n                    <p>{x}</p>" for x in sp["intro"])
    plain = sp["name"].replace("&amp;", "&")
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sp["faq"]]}, ensure_ascii=False)
    crumbs_ld = breadcrumbs([("Services", "work.html"), (plain, sp["slug"])])
    guides_for = [g for g in GUIDES if g["service"] == sp["slug"]]
    guide_links = "".join(f"""
                    <p class="guide-link">Guide: <a href="{g['slug']}">{g['h1']}</a></p>""" for g in guides_for)
    schema = ('    <script type="application/ld+json">\n'
              '    {"@context":"https://schema.org","@type":"Service","name":"' + plain + '","serviceType":"' + plain + '",'
              '"url":"https://exypnosit.com/' + sp["slug"] + '",'
              '"provider":{"@type":"ProfessionalService","name":"Exypnos IT","url":"https://exypnosit.com/","email":"info@exypnosit.com"},'
              '"areaServed":[{"@type":"City","name":"London"},{"@type":"Country","name":"United Kingdom"},{"@type":"Place","name":"Europe"},{"@type":"Country","name":"Türkiye"},{"@type":"Country","name":"United States"},{"@type":"City","name":"Dubai"}]}\n'
              '    </script>\n'
              '    <script type="application/ld+json">' + faq_ld + '</script>\n'
              '    <script type="application/ld+json">' + crumbs_ld + '</script>\n')
    body = f"""
    <main id="main">
        <section class="photo page-head" style="background-image:url('{HEAD_IMG[sp['img']]}')">
            <div class="wrap">
                <p class="crumbs"><a href="work.html">Services</a></p>
                <h1>{sp['h1']}</h1>
                <p>{sp['lede']}</p>
                <div class="actions"><a class="btn btn-tan" href="contact.html">{sp['cta']}</a></div>
            </div>
        </section>

        <section class="section">
            <div class="wrap split split-text">
                <div>
                    <h2>{sp['intro_h']}</h2>{intro}{guide_links}
                </div>
                <div>
                    <h2>What's included</h2>
                    <ul class="ticks">{included}
                    </ul>
                </div>
            </div>
        </section>

        <section class="section section-mist">
            <div class="wrap">
                <div class="section-head">
                    <h2>How it works</h2>
                </div>
                <ol class="steps">{steps}
                </ol>
            </div>
        </section>

        <section class="section">
            <div class="wrap faq-wrap">
                <h2>Common questions</h2>
                <div class="faq">{faq}
                </div>
            </div>
        </section>

        <section class="section section-mist related">
            <div class="wrap">
                <h2>Other services</h2>
                <div class="related-grid">{others}
                </div>
            </div>
        </section>
{CTA}    </main>
"""
    return page(body, sp["title"], sp["desc"], sp["slug"], "work", schema)


CITIES = ["London", "Copenhagen", "Dublin", "Barcelona", "Istanbul", "Dubai", "Nashville", "Boston"]


def about():
    cities = "".join(f"\n                    <li>{c}</li>" for c in CITIES)
    org = json.dumps({"@context": "https://schema.org", "@type": "AboutPage", "url": "https://exypnosit.com/about.html",
        "name": "About Exypnos IT",
        "mainEntity": {"@type": "ProfessionalService", "name": "Exypnos IT", "legalName": "Exypnos IT Ltd",
            "foundingDate": "2022", "url": "https://exypnosit.com/", "email": "info@exypnosit.com",
            "logo": "https://exypnosit.com/images/logo.svg",
            "identifier": {"@type": "PropertyValue", "propertyID": "Companies House number", "value": "14564114"},
            "description": "London based IT services company with international reach, delivering desk moves, 1st line IT support, AV installation and IT consultancy through a trusted network of vetted, experienced IT and AV freelancers.",
            "areaServed": [{"@type": "City", "name": c} for c in CITIES]}}, ensure_ascii=False)
    schema = ('    <script type="application/ld+json">' + org + '</script>\n'
              '    <script type="application/ld+json">' + breadcrumbs([("About", "about.html")]) + '</script>\n')
    body = f"""
    <main id="main">
        <section class="photo page-head" style="background-image:url('{IMG_DESKS}')">
            <div class="wrap">
                <h1>About Exypnos IT</h1>
                <p>A London based IT services company with international reach, delivering through a trusted network of experienced IT and AV specialists.</p>
            </div>
        </section>

        <div class="wrap">
            <div class="facts facts-about">
                <div class="fact">{icon('calendar')}<div><h2>Founded in 2022</h2><p>An established limited company, registered in England and Wales.</p></div></div>
                <div class="fact">{icon('team')}<div><h2>45+ years' experience</h2><p>Combined experience across corporate and commercial IT.</p></div></div>
                <div class="fact">{icon('globe')}<div><h2>8 cities, 3 continents</h2><p>Projects delivered across Europe, the Middle East and the US.</p></div></div>
            </div>
        </div>

        <section class="section">
            <div class="wrap split split-text">
                <div>
                    <h2>Who we are</h2>
                    <p>Exypnos IT is run by a team of industry experts with more than 45 years of combined experience in corporate and commercial IT, from capital builds such as new offices and fit outs to the day to day support that keeps them running.</p>
                    <p>We're based in London and work wherever our clients need us. Projects range from a single desk to rollouts of 60 workstations.</p>
                </div>
                <div>
                    <h2>How we deliver</h2>
                    <ul class="ticks">
                        <li>{icon('check')}<div><h3>A trusted network</h3><p>Every job is assigned to vetted, experienced freelancers from our network of IT and AV specialists.</p></div></li>
                        <li>{icon('check')}<div><h3>Certified, experienced people</h3><p>Our engineers hold industry standard certifications and bring hands on experience to each project.</p></div></li>
                        <li>{icon('check')}<div><h3>International reach</h3><p>The network lets us put the right people on site in London and abroad, without you managing separate suppliers.</p></div></li>
                    </ul>
                </div>
            </div>
        </section>

        <section class="section section-mist">
            <div class="wrap split split-text">
                <div>
                    <h2>One point of contact</h2>
                    <p>You deal with our support team and the technicians appointed to your project. If you'd rather not coordinate with engineers directly, the support team can handle all communication for you.</p>
                </div>
                <div>
                    <h2>Where we've worked</h2>
                    <ul class="city-list">{cities}
                    </ul>
                </div>
            </div>
        </section>

        <section class="section">
            <div class="wrap">
                <div class="company-box">
                    <h2>Company details</h2>
                    <p>Exypnos IT Ltd is registered in England and Wales, company number <a href="https://find-and-update.company-information.service.gov.uk/company/14564114">14564114</a>. Registered office: 71&ndash;75 Shelton Street, Covent Garden, London WC2H 9JQ.</p>
                    <p>Email <a href="mailto:info@exypnosit.com">info@exypnosit.com</a> or use our <a href="contact.html">contact form</a>.</p>
                </div>
            </div>
        </section>
{CTA}    </main>
"""
    return page(body, "About Exypnos IT | London IT Services with International Reach",
                "Exypnos IT Ltd is a London based IT services company founded in 2022, delivering desk moves, IT support and AV through a trusted network of vetted, experienced IT and AV freelancers.",
                "about.html", "about", schema)


(SITE / "index.html").write_text(index())
(SITE / "privacy.html").write_text(privacy())
(SITE / "work.html").write_text(work())
(SITE / "contact.html").write_text(contact())
for sp in SERVICE_PAGES:
    (SITE / sp["slug"]).write_text(service_page(sp))
for g in GUIDES:
    (SITE / g["slug"]).write_text(guide_page(g))
(SITE / "guides.html").write_text(guides_index())
(SITE / "about.html").write_text(about())
print("built")
