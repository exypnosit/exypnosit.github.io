"""Content for the four service pages. Plain facts only: no stats, client names or certifications."""

COVER = "London, the UK, Europe, Türkiye, the US and Dubai"

SERVICE_PAGES = [
    dict(
        slug="desk-moves.html", key="desk", icon="desk", img="desks",
        name="Desk moves &amp; workspace management",
        title="Office Desk Moves &amp; Workstation Relocation | Exypnos IT",
        desc="Office desk moves and workstation relocations, from a single desk to a whole floor. Planned out of hours so your team starts the next day as normal. " + COVER + ".",
        h1="Office desk moves and workstation relocations",
        lede="From one desk to a whole floor, we disconnect, move and reconnect your equipment so people sit down to a working setup.",
        cta="Ask about a desk move",
        intro_h="Moves planned around your working day",
        intro=[
            "Moving desks sounds simple until screens, docks, phones and cabling are involved. We plan each move with your team, label and track every item, and do the physical work out of hours where needed, so the next morning starts as normal.",
            "We work with businesses in " + COVER + ", on everything from small office reshuffles to floor by floor relocations and workstation refreshes.",
        ],
        included=[
            ("Planning and surveys", "We agree what's moving, where it's going and when, and check the destination desks, power and network points before move day."),
            ("Disconnection and labelling", "Each workstation is disconnected, labelled and packed so every item ends up at the right desk."),
            ("Moving and reconnection", "Screens, docks, computers, phones and peripherals are moved and reconnected, with cables tidied."),
            ("Testing and sign off", "We check each desk powers on, connects to the network and displays correctly before we leave."),
            ("Workstation rollouts and refreshes", "New equipment set up at scale, with old equipment removed and handled the way you need."),
        ],
        steps=[
            ("Tell us about the move", "How many desks, where they're going and when you'd like it done."),
            ("We plan and survey", "We confirm the details, check the new location and send a clear quote."),
            ("We move and reconnect", "The move happens to plan, out of hours where needed."),
            ("We test and hand over", "Every desk is checked, and anything left over goes back to your IT team."),
        ],
        faq=[
            ("Can you move desks outside office hours?", "Yes. Most moves are done in the evening or at the weekend so your team isn't disrupted."),
            ("How big a move can you handle?", "Anything from a single workstation to an entire floor. Larger moves are planned in phases."),
            ("Do you work with our own IT team?", "Yes. We follow your processes and ticketing, and hand back to your team once everything has been tested."),
        ],
    ),
    dict(
        slug="it-support.html", key="support", icon="headset", img="cables",
        name="1st line IT support",
        title="1st Line IT Support &amp; Out of Hours Help Desk | Exypnos IT",
        desc="Out of hours 1st line IT support and ticket management that works alongside your own IT team. Extra help desk cover without extra headcount. " + COVER + ".",
        h1="1st line IT support and out of hours help desk",
        lede="Help desk cover that works alongside your own IT team, so your employees get help when they need it.",
        cta="Ask about 1st line support",
        intro_h="Extra cover without extra headcount",
        intro=[
            "Your IT team can't be everywhere at once. We take on 1st line requests such as password resets, account and access problems, device issues and how to questions. We log and resolve them in your ticketing system and pass on anything that needs your team.",
            "Out of hours cover means people working early, late or in other time zones still have someone to turn to, and your own team can focus on bigger work.",
        ],
        included=[
            ("Out of hours 1st line support", "Cover for evenings, weekends and the hours your own team is offline."),
            ("Ticket management", "Requests logged, prioritised and kept up to date in your existing system, so nothing gets lost."),
            ("Emergency support", "A quick response when something stops people working."),
            ("Ongoing maintenance and monitoring", "Routine checks and housekeeping that stop small problems turning into bigger ones."),
        ],
        steps=[
            ("We learn your setup", "Your systems, your processes and who to escalate to."),
            ("We agree the cover", "The hours, the types of request and how quickly you need a response."),
            ("We start taking tickets", "Working inside your tools, following your processes."),
            ("We review together", "Regular check ins to adjust the cover as your needs change."),
        ],
        faq=[
            ("Do you replace our IT team?", "No. We extend it, handling 1st line work so your team can focus on projects and more complex issues."),
            ("Which ticketing system do you use?", "Yours. We work inside your existing tools rather than adding another one."),
            ("Can you support people in other countries?", "Yes. Out of hours cover suits teams spread across time zones, and we work with businesses in " + COVER + "."),
        ],
    ),
    dict(
        slug="av-installation.html", key="av", icon="video", img="room",
        name="AV installation",
        title="Meeting Room AV &amp; Video Conferencing Installation | Exypnos IT",
        desc="Meeting room AV installation: displays, audio, video conferencing and room control for offices and hybrid working. " + COVER + ".",
        h1="Meeting room AV installation",
        lede="Displays, audio, video conferencing and room control, set up so meetings start on time and everyone can be seen and heard.",
        cta="Ask for an AV quote",
        intro_h="Rooms that work for hybrid meetings",
        intro=[
            "A good meeting room should just work. We install and set up the screens, cameras, microphones and speakers your rooms need, connect them to the meeting platform you already use, and make sure anyone can start a call without help.",
            "We fit out everything from small huddle rooms to boardrooms and collaboration spaces, for offices in " + COVER + ".",
        ],
        included=[
            ("Displays and screens", "Mounted, connected and positioned so the whole room can see them."),
            ("Audio systems", "Microphones and speakers set up so everyone is heard clearly, in the room and on the call."),
            ("Video conferencing", "Cameras and conferencing equipment configured for your meeting platform."),
            ("Room control integrations", "Simple controls so anyone can start a meeting without calling IT."),
            ("Neat cabling", "Cables managed and hidden where possible for a clean finish."),
        ],
        steps=[
            ("Tell us about the rooms", "How many rooms, their size and how you use them."),
            ("We design the setup", "We recommend the equipment and layout, then send a clear quote."),
            ("We install", "Out of hours where needed, so meetings carry on as normal."),
            ("We test and show your team", "Every room is tested, and we show your people how to use it."),
        ],
        faq=[
            ("Which meeting platforms do you work with?", "We set rooms up for the platform your business already uses, such as Microsoft Teams or Zoom."),
            ("Can you upgrade our existing rooms?", "Yes. We keep what still works and replace what doesn't."),
            ("Will installation disrupt the office?", "We schedule installs out of hours where needed, so the room is ready when people arrive."),
        ],
    ),
    dict(
        slug="it-consultancy.html", key="consultancy", icon="chart", img="cables",
        name="Enterprise IT consultancy",
        title="Enterprise IT Consultancy: Networks, Systems &amp; Azure | Exypnos IT",
        desc="Enterprise IT consultancy on system design, network optimisation and Azure. Practical recommendations to make your IT more efficient, reliable and secure. Free first consultation.",
        h1="Enterprise IT consultancy",
        lede="Practical advice on system design, networks and Azure, based on how your business actually works.",
        cta="Book a free consultation",
        intro_h="Advice you can act on",
        intro=[
            "Not sure where to start with improving your IT? We begin by learning how your business works, what slows people down and where the risks are. Then we recommend clear, practical changes to make your systems more efficient, reliable and secure.",
            "Our background is in enterprise IT, covering end user support, networks, Azure and meeting room AV, so our advice is grounded in how things work day to day.",
        ],
        included=[
            ("System design and implementation", "Planning new systems, or changes to existing ones, and helping put them in place."),
            ("Network optimisation", "Finding and fixing what makes your network slow or unreliable."),
            ("Azure utilisation", "Getting more from Azure, from choosing the right services to keeping costs sensible."),
            ("Efficiency, reliability and security", "Clear recommendations, prioritised so you know what to do first."),
        ],
        steps=[
            ("Free first consultation", "A conversation about where you are and what you want to improve."),
            ("We review your setup", "We look at your systems, network and ways of working."),
            ("We recommend", "A clear, prioritised plan with practical next steps."),
            ("We help put it in place", "If you'd like us to, we carry out the changes with your team."),
        ],
        faq=[
            ("Is the first consultation free?", "Yes. It's a chance to talk through your situation and see whether we can help."),
            ("Do you only advise, or do the work too?", "Both. You can take our recommendations to your own team or ask us to carry them out."),
            ("Do we need to be using Azure?", "No. We advise on your systems and network whatever you use, and on Azure if it's part of your setup or plans."),
        ],
    ),
]
