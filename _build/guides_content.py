"""Guide pages: answer-first articles for SEO and AI answer engines.
Each guide: slug, title (search), desc, h1 (the question), answer (short direct answer),
sections [(h2, html)], service (slug of related service page), service_name, faq [(q, a)].
Facts kept general and verifiable; no prices, stats or client claims."""

PUBLISHED = "2026-12-05"

GUIDES = [
    dict(
        slug="guide-office-move-it-checklist.html",
        title="Office Move IT Checklist: Moving Desks Without Downtime | Exypnos IT",
        desc="A practical IT checklist for an office move or desk move: what to plan, label, test and hand over so your team starts the next morning with everything working.",
        h1="How do you move office desks without IT downtime?",
        short="An office move IT checklist",
        answer="Plan the move from an up to date list of every desk and device, check power and network points at the new location before move day, label everything, do the physical work out of hours, then test every desk before people arrive. Most downtime comes from skipping the survey or the testing, not from the move itself.",
        sections=[
            ("Before the move: plan and survey", """
                <ul>
                    <li><strong>List what's moving.</strong> Record each desk, who sits there and what's on it: screens, dock, computer, phone, headset and any peripherals.</li>
                    <li><strong>Map old desks to new ones.</strong> A simple floor plan or spreadsheet with an old and new desk number for every person prevents most mix ups on the day.</li>
                    <li><strong>Survey the destination.</strong> Check every new desk has working power, a live network point or good wireless coverage, and the right docks or cables.</li>
                    <li><strong>Agree the timing.</strong> Evenings and weekends avoid disruption, but confirm building access, lifts and loading bays with building management first.</li>
                    <li><strong>Tell people what to expect.</strong> Ask staff to clear desks, take personal items and log off. Tell them where they'll sit and who to contact if something isn't working.</li>
                </ul>"""),
            ("On move day: disconnect, label and move", """
                <ul>
                    <li><strong>Label before unplugging.</strong> Every item gets a label with its new desk number, including cables and power supplies.</li>
                    <li><strong>Keep sets together.</strong> Pack each desk's equipment together so a screen never ends up at the wrong desk.</li>
                    <li><strong>Reconnect neatly.</strong> Plug everything back in at the new desk and tidy the cables as you go. It's much harder to do afterwards.</li>
                </ul>"""),
            ("After the move: test and hand over", """
                <p>Before anyone arrives, check that each desk powers on, connects to the network, shows the right display layout and that phones and headsets work. Keep a short list of anything that couldn't be fixed and pass it to your IT team, so the first morning starts with known issues rather than surprises.</p>
                <p>Have someone available for the first few hours of the next working day. Small problems such as a loose cable or a screen in the wrong order are quick to fix when someone is on hand.</p>"""),
            ("Common mistakes to avoid", """
                <ul>
                    <li>Assuming network points at the new location are live without testing them.</li>
                    <li>Unplugging before labelling, which leads to mixed up docks and power supplies.</li>
                    <li>Moving during working hours to save time, then losing more time to disruption.</li>
                    <li>Leaving no one available the next morning to fix small issues.</li>
                </ul>"""),
        ],
        service="desk-moves.html", service_name="desk moves",
        faq=[
            ("How long does an office desk move take?", "It depends on the number of desks and the distance, but a well planned move of a team or a floor is usually done in an evening or over a weekend so people start the next working day at their new desks."),
            ("Should IT be involved in an office move?", "Yes. Furniture movers can move desks, but someone needs to disconnect, label, reconnect and test the IT equipment, and check the network at the new location."),
        ],
    ),
    dict(
        slug="guide-meeting-room-av.html",
        title="What AV Does a Meeting Room Need for Teams or Zoom? | Exypnos IT",
        desc="What audio visual equipment a meeting room needs for hybrid meetings on Microsoft Teams or Zoom: screens, cameras, microphones and controls, by room size.",
        h1="What AV equipment does a meeting room need?",
        short="Meeting room AV by room size",
        answer="Every hybrid meeting room needs four things: a screen everyone can see, a camera that shows the people in the room, microphones and speakers that pick up and play back speech clearly, and a simple way to start the meeting. The right equipment depends mostly on the room size and the meeting platform you use, such as Microsoft Teams or Zoom.",
        sections=[
            ("The four essentials", """
                <ul>
                    <li><strong>Display.</strong> Big enough for the person furthest from the screen to read shared content. Larger rooms often need two screens: one for people, one for content.</li>
                    <li><strong>Camera.</strong> Positioned at the front of the room, close to the screen, with a field of view that covers every seat.</li>
                    <li><strong>Audio.</strong> Microphones that cover the whole table and speakers that reach the whole room. Poor audio ruins more meetings than poor video.</li>
                    <li><strong>Control.</strong> A touch panel or one button way to join, so anyone can start a meeting without help.</li>
                </ul>"""),
            ("Matching equipment to room size", """
                <p>Microsoft's planning guidance for Teams Rooms groups spaces by size and number of people, roughly:</p>
                <table>
                    <thead><tr><th scope="col">Room</th><th scope="col">People</th><th scope="col">Typical setup</th></tr></thead>
                    <tbody>
                        <tr><td>Focus or huddle</td><td>2 to 4</td><td>An all in one video bar and a single screen</td></tr>
                        <tr><td>Small</td><td>4 to 6</td><td>A video bar, single screen and touch controller</td></tr>
                        <tr><td>Medium</td><td>6 to 12</td><td>A video bar or camera system, a 65 inch or larger screen and extra table microphones</td></tr>
                        <tr><td>Large</td><td>12 to 16</td><td>Separate camera, microphone arrays and speakers, with 85 inch or larger screens or projection</td></tr>
                    </tbody>
                </table>
                <p>Certified meeting room devices are certified for a target room size, so choosing hardware rated for your room matters more than choosing the most expensive option.</p>"""),
            ("Teams, Zoom or both?", """
                <p>Most meeting room systems are built for one main platform, such as Microsoft Teams Rooms or Zoom Rooms, and can usually join meetings on other platforms too. Choose the system around the platform your business uses most, and check that the devices are certified for it.</p>"""),
            ("Things that are easy to overlook", """
                <ul>
                    <li><strong>Room acoustics.</strong> Glass walls and hard surfaces cause echo. Soft furnishings or acoustic panels can make a bigger difference than a better microphone.</li>
                    <li><strong>Lighting.</strong> Bright windows behind people leave faces in shadow on camera. Blinds help.</li>
                    <li><strong>Cabling and power.</strong> Plan where cables run before installation so the finish is clean and nothing is a trip hazard.</li>
                    <li><strong>Network.</strong> Meeting room devices should have a reliable wired connection where possible.</li>
                </ul>"""),
        ],
        service="av-installation.html", service_name="meeting room AV installation",
        faq=[
            ("Do I need a separate camera and microphones?", "Not for small rooms. An all in one video bar with a built in camera, microphones and speakers suits most huddle and small rooms. Larger rooms usually need separate microphones, speakers and sometimes cameras."),
            ("Can one meeting room work with both Teams and Zoom?", "Usually, yes. Most systems are built around one main platform and can join meetings on others, but it's worth checking before you buy."),
        ],
    ),
    dict(
        slug="guide-first-line-it-support.html",
        title="What Is 1st Line IT Support? 1st vs 2nd vs 3rd Line Explained | Exypnos IT",
        desc="What 1st line IT support covers, how it differs from 2nd and 3rd line support, and when it makes sense to outsource 1st line help desk work.",
        h1="What is 1st line IT support?",
        short="1st, 2nd and 3rd line support explained",
        answer="1st line IT support is the first point of contact when someone has an IT problem. It handles common, well understood requests such as password resets, account access, device problems and how to questions, logs everything as a ticket, and passes anything more complex to 2nd or 3rd line support.",
        sections=[
            ("What 1st line support typically covers", """
                <ul>
                    <li>Password resets and account lockouts</li>
                    <li>Access to systems, shared drives and applications</li>
                    <li>Laptop, docking station, screen and printer problems</li>
                    <li>Email, calendar and meeting app issues</li>
                    <li>Setting up equipment for new starters</li>
                    <li>How to questions about everyday software</li>
                    <li>Logging, prioritising and updating tickets</li>
                </ul>"""),
            ("1st, 2nd and 3rd line: the difference", """
                <table>
                    <thead><tr><th scope="col">Level</th><th scope="col">What it handles</th></tr></thead>
                    <tbody>
                        <tr><td>1st line</td><td>The first point of contact. Common issues fixed quickly, using known solutions. Everything else is escalated with clear notes.</td></tr>
                        <tr><td>2nd line</td><td>Deeper technical problems that need more investigation, such as faults with specific systems, servers or network devices.</td></tr>
                        <tr><td>3rd line</td><td>Specialist and expert work: complex infrastructure, design changes and problems that need a vendor or an architect.</td></tr>
                    </tbody>
                </table>
                <p>Good 1st line support makes the other levels more effective, because they receive fewer interruptions and better information.</p>"""),
            ("When to outsource 1st line support", """
                <p>Outsourcing 1st line support makes sense when your own IT team spends much of its time on routine requests, when people need help outside your team's working hours, or when demand rises during busy periods such as office moves and rollouts.</p>
                <p>The best arrangements work inside your existing ticketing system and follow your processes, so your team keeps full visibility and nothing gets lost between two systems.</p>"""),
        ],
        service="it-support.html", service_name="1st line IT support",
        faq=[
            ("Is 1st line support the same as a help desk?", "Mostly, yes. The help desk or service desk is usually where 1st line support happens: it's the team people contact first."),
            ("Does outsourcing 1st line support replace our IT team?", "No. It takes routine work off your team so they can focus on projects and complex problems."),
        ],
    ),
    dict(
        slug="guide-out-of-hours-it-support.html",
        title="Out of Hours IT Support: When You Need It and How It Works | Exypnos IT",
        desc="When a business needs out of hours IT support, what it covers, and how it can work alongside your own IT team without adding headcount.",
        h1="When does a business need out of hours IT support?",
        short="Out of hours IT support explained",
        answer="A business needs out of hours IT support when people work outside its IT team's hours, when an outage at night or at the weekend would be costly, or when planned work such as moves, installs and updates has to happen while the office is empty. It extends cover without the cost of hiring for evenings and weekends.",
        sections=[
            ("Signs you need it", """
                <ul>
                    <li>Staff work early, late, at weekends or in other time zones.</li>
                    <li>Problems reported overnight wait until morning and slow down the start of the day.</li>
                    <li>Your IT team regularly works late to fit in changes that can't happen during the day.</li>
                    <li>Office moves, installs or rollouts need to happen while the building is empty.</li>
                </ul>"""),
            ("What out of hours support usually covers", """
                <ul>
                    <li>Answering and logging requests outside office hours</li>
                    <li>Fixing common problems such as access, accounts and devices</li>
                    <li>Escalating urgent issues to the right person, following agreed rules</li>
                    <li>Planned work such as desk moves, installs and updates</li>
                </ul>"""),
            ("How it works alongside your own team", """
                <p>The most effective out of hours support uses your existing ticketing system and processes. Requests raised overnight are already logged and updated when your team starts in the morning, with clear notes on what was done and what still needs attention.</p>
                <p>Before starting, agree the hours to be covered, the types of request handled, what counts as urgent and who to contact when something needs escalating.</p>"""),
        ],
        service="it-support.html", service_name="out of hours IT support",
        faq=[
            ("Is out of hours support only for emergencies?", "No. It covers everyday requests from people working outside normal hours, as well as urgent issues and planned work."),
            ("Do we need 24/7 cover?", "Not always. Many businesses only need cover for evenings, weekends or the hours that match their teams in other time zones."),
        ],
    ),
    dict(
        slug="guide-reduce-azure-costs.html",
        title="How to Reduce Your Azure Costs: Practical Steps | Exypnos IT",
        desc="Practical ways to reduce Microsoft Azure costs: Azure Advisor, right sizing, shutting down idle resources, reservations, savings plans, Azure Hybrid Benefit and budgets.",
        h1="How can a business reduce its Azure costs?",
        short="Practical ways to cut Azure spend",
        answer="Start with Azure Advisor's cost recommendations, then remove or resize resources you don't need, switch off development and test machines when they're not in use, commit to reservations or a savings plan for steady workloads, use Azure Hybrid Benefit if you have eligible licences, and set budgets and alerts so costs don't creep back up.",
        sections=[
            ("1. Start with Azure Advisor", """
                <p>Azure Advisor reviews your usage and recommends savings, such as underused virtual machines and opportunities to buy reservations or a savings plan. Its cost optimisation workbook brings these recommendations together in one place. It's free and the quickest place to start.</p>"""),
            ("2. Remove and resize what you don't need", """
                <ul>
                    <li>Delete resources left behind by old projects, such as unattached disks, unused public IP addresses and old snapshots.</li>
                    <li>Resize virtual machines that consistently use only a small share of their capacity.</li>
                    <li>Move data that's rarely accessed to cheaper storage tiers.</li>
                </ul>"""),
            ("3. Switch things off when they're not used", """
                <p>Development and test machines often run around the clock but are only used during working hours. Scheduling them to stop overnight and at weekends can cut their running costs significantly.</p>"""),
            ("4. Commit where usage is steady", """
                <p><strong>Azure Reservations</strong> give the biggest discount for stable, predictable workloads running on specific resources in a specific region. An <strong>Azure savings plan for compute</strong> is a commitment to an hourly spend over one or three years, and suits workloads that change over time. Both are worth considering once you understand your baseline usage.</p>"""),
            ("5. Use the licences you already own", """
                <p>If you have Windows Server or SQL Server licences with Software Assurance, <strong>Azure Hybrid Benefit</strong> lets you use them in Azure to reduce what you pay for those workloads.</p>"""),
            ("6. Keep costs visible", """
                <p>Use Microsoft Cost Management to set budgets and alerts, and tag resources by team or project so you can see who is spending what. Reviewing costs monthly stops them drifting back up.</p>"""),
        ],
        service="it-consultancy.html", service_name="Azure and IT consultancy",
        faq=[
            ("What's the difference between a reservation and a savings plan?", "A reservation commits to specific resources in a specific region and suits steady workloads. A savings plan commits to an hourly spend and applies more flexibly across eligible compute services."),
            ("Where should we start if our Azure bill is too high?", "Start with Azure Advisor's cost recommendations and remove anything unused. That often finds quick savings before you consider longer commitments."),
        ],
    ),
]
