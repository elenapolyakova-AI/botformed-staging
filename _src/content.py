"""All words on the site. Change the text here, then run build.py."""

import rulings

SITE = {
    'legal_date': 'January 2, 2027',  # "last updated" on the legal pages: change it with every change to them
    'launch_date': 'December 27, 2026',  # shown on the legal pages
    'web3forms_key': '5110f06a-afde-493e-9fbd-8e0dd40a23b8',   # paste the Web3Forms access key here; it is not a secret
    'cloudflare_token': '9dc12dbfd9d843cda97f162b13abff72',   # Cloudflare Web Analytics token; when set, the live site counts visits and the privacy notice says so
    'story': 'When someone asks what your AI did, have the answer.',
}
STORY_H1 = 'When someone asks what your AI did, <em>have the answer.</em>'
STORY_LEDE = 'We set up AI for companies with science, contracts and confidential data: what it may open, what record is kept, and who checks the result.'

NAV = [('business', 'Business'), ('science', 'Science and IP'), ('management', 'Governance'), ('law', 'Law'),
       ('ai-rulings', 'Court rulings'), ('services', 'Services')]   # a page on hold is left out of the live menu


def pic(name, alt, w=1200, h=800, eager=False):
    return f'<img src="assets/img/{name}.webp" alt="{alt}" width="{w}" height="{h}"{"" if eager else " loading=lazy"}>'


def hero(h1, lede, img, buttons=''):
    return f'''<section class="hero"><div class="wrap"><div><h1>{h1}</h1><p class="lede">{lede}</p>{buttons}</div>{img}</div></section>'''


def cta(head, text, label='Ask about the AI check', href='contact.html#ai-check'):
    return f'<section class="cta"><div class="wrap"><h2>{head}</h2><p>{text}</p><a class="btn" href="{href}">{label}</a></div></section>'


def rows(items):
    return '<dl class="rows">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in items) + '</dl>'


SHARE = '<p class="share" data-share>Share this guide: <a data-to="linkedin" href="https://www.linkedin.com/company/botformed/">LinkedIn</a> <a data-to="x" href="https://x.com/botformed">X</a></p>'

PRIVATE = '<p class="note"><strong>Please keep confidential details out of this form.</strong> Do not include details of a legal dispute. Writing to us does not make you a client.</p>'
CONSENT = '<p class="hint">By sending this form you accept our <a href="terms.html">website terms</a> and <a href="disclaimer.html">disclaimer</a>. Our <a href="privacy.html">privacy notice</a> says what happens to your details.</p>'


def form(fid, subject, fields, button, note=PRIVATE, done=''):
    return f'''<form class="form" id="{fid}" data-subject="{subject}" data-done="{done}" novalidate>
{fields}
<div class="trap" aria-hidden="true"><label>Leave this box empty<input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
{note}
<button class="btn" type="submit">{button}</button>
{CONSENT}
<div class="status" role="status" tabindex="-1" hidden></div>
<noscript><p class="note">This form needs JavaScript. Please write to info@botformed.com instead.</p></noscript>
</form>'''


def field(fid, name, label, kind='text', req=False, auto='', hint=''):
    r = ' required' if req else ''
    star = '' if req else ' <span class="opt">(optional)</span>'
    a = f' autocomplete="{auto}"' if auto else ''
    h = f'<span class="hint" id="{fid}-{name}-h">{hint}</span>' if hint else ''
    d = f' aria-describedby="{fid}-{name}-h"' if hint else ''
    i = f'{fid}-{name}'
    box = (f'<textarea id="{i}" name="{name}" rows="5" maxlength="4000"{r}{d}></textarea>' if kind == 'area'
           else f'<input id="{i}" name="{name}" type="{kind}" maxlength="200"{a}{r}{d}>')
    return f'<div class="field"><label for="{i}">{label}{star}</label>{h}{box}</div>'


def choice(fid, name, legend, options, kind='radio', hint='', req=False):
    h = f'<span class="hint">{hint}</span>' if hint else ''
    r = ' required' if req else ''
    opts = ''.join(f'<label class="tick"><input type="{kind}" name="{name}" value="{o}"{r}>{o}</label>' for o in options)
    star = '' if req else ' <span class="opt">(optional)</span>'
    return f'<fieldset class="field"><legend>{legend}{star}</legend>{h}{opts}</fieldset>'


def people(fid):
    return (field(fid, 'name', 'Name', req=True, auto='name') + field(fid, 'email', 'Work email', 'email', True, 'email')
            + field(fid, 'company', 'Company', auto='organization') + field(fid, 'role', 'Your role', auto='organization-title'))


CONTACT_FORM = form('contact-form', 'Website enquiry',
    people('contact-form') + field('contact-form', 'phone', 'Phone', 'tel', auto='tel') + field('contact-form', 'message', 'How can we help?', 'area', True), 'Send')
CHECK_FORM = form('check-form', 'AI check request',
    people('check-form')
    + choice('check-form', 'company_size', 'How many people work there?', ['1 to 20', '21 to 100', '101 to 500', 'More than 500'])
    + choice('check-form', 'tools', 'Which AI tools are in use, as far as you know?', ['ChatGPT', 'Claude', 'Microsoft Copilot', 'Gemini', 'Other', 'Not sure'], 'checkbox')
    + choice('check-form', 'dispute', 'Is a legal dispute under way or expected?', ['No', 'Yes', 'I would rather discuss it'], hint='Please do not describe it here. If there is one, we would want your lawyer to be involved from the start.', req=True)
    + field('check-form', 'message', 'What would you most like to find out?', 'area'), 'Request the AI check')

NEWS_FORM = form('news-form', 'Newsletter sign-up',
    field('news-form', 'email', 'Email', 'email', True, 'email')
    + choice('news-form', 'reads_for', 'What do you read for?', [v[0] for v in rulings.VIEWS.values()], 'checkbox'), 'Sign up',
    '<p class="note">We will send the newsletter and nothing else. Every issue has a link to stop it.</p>', 'You are on the list. The next issue will come to you by email.')

QUESTIONS = [
    ('Do you have a list of the AI tools your people use, including personal accounts?', 'Ask each team which tools they use for work, and on whose account. Write the list down.'),
    ('Do you know which folders, mailboxes and shared drives each tool can open?', 'Check the connections in each tool. Remove any that nobody can explain.'),
    ('Did a named person approve each of those connections?', 'Give one person the job of approving connections, and note the date and reason.'),
    ('Do you know whether each vendor may train its models on what you enter?', 'Read the terms for the exact plan you pay for. Business and personal plans often differ.'),
    ('Do you know how long each tool keeps prompts, answers and logs?', 'Find the retention setting. Decide on a period with your lawyer, rather than keeping the default by accident.'),
    ('Is there a written rule on what must never go into an AI tool?', 'Start with one page: trade secrets, other people’s confidential documents, personal data.'),
    ('Do people check AI answers against the original source before using them?', 'Name who checks, and what counts as checked, for each kind of work.'),
    ('Could you show who checked an important AI-assisted result?', 'Keep a short note with the result: who checked it, against what, and when.'),
    ('When someone leaves, is their access to AI tools and their history dealt with?', 'Add AI accounts to the leaver checklist, next to email and laptop.'),
    ('If a dispute began today, would you know which AI records exist and where?', 'Make a map of where the records sit. Your lawyer decides what must be kept.'),
]
CHECKLIST = '<form id="checklist" class="checklist"><ol>' + ''.join(
    f'<li data-fix="{fix}"><fieldset><legend>{q}</legend>' + ''.join(f'<label class="tick"><input type="radio" name="q{i}" value="{v}">{v}</label>' for v in ('Yes', 'Partly', 'No or not sure')) + '</fieldset></li>'
    for i, (q, fix) in enumerate(QUESTIONS, 1)) + '</ol><button class="btn" type="submit">Show my list</button><div id="result" class="result" tabindex="-1" hidden></div></form>'

SERVICES = [
    ('ai-check', 'The AI check', 'Two weeks', 'Start here. We find out what AI is in use and what it can reach.',
     ['A list of the AI tools in use and what each one can open', 'Whether each vendor may train on your data', 'How long prompts, answers and logs are kept', 'The ten most important fixes, in order']),
    ('records', 'AI records and dispute readiness', 'Three to four weeks, with your lawyer', 'For companies that want their records in order before a dispute begins.',
     ['A map of where AI records are kept', 'A list of retention settings, for your administrator to change as your lawyer instructs', 'Working instructions for staff', 'A practice run: “A dispute starts today. What do we save?”']),
    ('research', 'Research workspace', 'Four to eight weeks', 'For teams that want AI on their research without mixing secrets, facts and guesses.',
     ['Research files sorted by sensitivity', 'Approved AI for each level', 'Sources ranked by reliability', 'A test set of questions with known answers']),
    ('oversight', 'Monthly oversight', 'Month by month', 'AI tools change often. We keep watch after the first work is done.',
     ['New tools reviewed before they are connected', 'Settings checked again', 'One page for management every month']),
    ('briefing', 'Management briefing', '90 minutes', 'For a leadership team that wants to understand the questions before starting any work.',
     ['What AI tools can open and what they keep', 'What courts have begun to ask', 'Which decisions belong to management']),
]
SERVICES_HTML = ''.join(f'<section class="service" id="{i}"><div><h2>{n}</h2><p class="time">{t}</p></div><div><p>{d}</p><h3>What you receive</h3><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div></section>' for i, n, t, d, items in SERVICES)

FOUR = rows([
    ('What could it see?', 'The folders, mail, shared drives and connected tools it was able to open.'),
    ('Who allowed it?', 'A named person and a written rule.'),
    ('What was kept?', 'The prompts, answers and logs, and for how long.'),
    ('Who checked?', 'A person who compared the result with the original source.'),
])

PAGES = {}
PAGES['home'] = dict(title='Botformed | AI setup and records for technology companies',
    desc='Botformed sets up AI for companies with science, contracts and confidential data: what it may open, what record is kept, and who checks the result.',
    body=hero(STORY_H1, STORY_LEDE, pic('folders-on-the-table', 'Illustration: two colleagues study a table covered with folders, two of them red.', 1000, 1000, True),
        '<p class="buttons"><a class="btn" href="contact.html#ai-check">Ask about the AI check</a><a class="btn quiet" href="checklist.html">Try the ten questions</a></p>')
    + f'''<section class="band white"><div class="wrap split"><div><h2>Four questions someone will ask</h2><p>A judge, a customer, an investor or a board member may ask what your AI did with their information. Their questions come down to these four.</p></div>{FOUR}</div></section>
<section class="band"><div class="wrap"><h2>Where the questions come from</h2><div class="areas four">
<a href="business.html">{pic('reading-the-screen', 'Illustration: two colleagues look at a laptop screen together.')}<h3>Business</h3><p>Know what your pricing, hiring and meeting tools do in your company’s name.</p></a>
<a href="science.html">{pic('in-the-archive', 'Illustration: an engineer with a laptop looks up at shelves of files.', 1200, 445)}<h3>Science and IP</h3><p>Use AI on research and keep track of what is secret, what is proven and who owns the result.</p></a>
<a href="management.html">{pic('handing-over-the-memo', 'Illustration: a chief executive hands a thick memo to her general counsel.')}<h3>Corporate governance</h3><p>One page your board can read: which tools, which data, whose approval.</p></a>
<a href="law.html">{pic('reading-at-dusk', 'Illustration: a lawyer reads a letter at his desk at sunset.')}<h3>Law and disputes</h3><p>Know which AI tools hold records before your lawyer has to ask.</p></a>
</div></div></section>
<!--hold--><section class="band white"><div class="wrap split"><div><h2>Courts have started to answer</h2><p>Judges across the United States are deciding what companies must explain about AI. Our map shows their rulings by state and by federal circuit, in plain English. Each of the longer entries ends with a question to ask in your own company.</p><p class="buttons"><a class="btn" href="ai-rulings.html">Open the map</a><a class="btn quiet" href="newsletter.html">See the newsletter</a></p></div><a class="maplink" href="ai-rulings.html" aria-label="Open the map of AI rulings">{rulings.smallmap()}</a></div></section><!--/hold-->
<section class="band"><div class="wrap split"><div><h2>Start with the AI check</h2><p>In two weeks we find out which AI tools your company uses and what they can reach. You get a short report in plain English and a list of fixes in order of importance.</p><p><a class="btn quiet" href="services.html">See all services</a></p></div><ul class="receive">{''.join(f'<li>{x}</li>' for x in SERVICES[0][4])}</ul></div></section>'''
    + cta('Do you know what your AI can open right now?', 'Tell us where you are. We aim to reply within two working days.', 'Contact us', 'contact.html'))

PAGES['business'] = dict(title='Business', desc='AI in pricing, hiring, meetings and contracts: what to know about the tools your company buys, sells and talks about.',
    body=hero('AI already speaks for your company', 'It may suggest prices, sort job applicants, sit in on meetings and write to customers. When something goes wrong, people ask the company, and not the software.', pic('reading-the-screen', 'Illustration: two colleagues look at a laptop screen together.', eager=True))
    + f'''<section class="band white"><div class="wrap split"><div><h2>Three places to look first</h2><p>Start with the software you already have. Suppliers often add AI to it.</p></div>{rows([('Tools you buy', 'What does the supplier’s AI see, and does it use your data to serve your competitors?'), ('Tools that decide', 'Which prices, applicants or claims does software choose, and who looks at the ones it rejects?'), ('What you say about AI', 'Can you support each claim on your website, in your sales material and to your investors?')])}</div></section>'''
    + rulings.section('business')
    + '''<section class="band white"><div class="wrap split"><div><h2>What we do</h2></div><div><p>The AI check gives you a list of the AI tools in use, including those built into other software, and what each one can open. Your own people and your lawyer then decide what to change.</p><p><a href="services.html#ai-check">See the AI check</a></p></div></div></section>'''
    + cta('Which of your suppliers added AI this year?', 'If nobody has asked them, that is a good first question.'))

PAGES['law'] = dict(title='Law and disputes', desc='Put AI records in order before a dispute: what to list, what to keep, and what belongs to your lawyer.',
    body=hero('Before a dispute, know what your AI kept', 'AI chats and logs are records. It is easier to put them in order before anyone asks for them.', pic('reading-at-dusk', 'Illustration: a lawyer reads a letter at his desk at sunset.', eager=True))
    + f'''<section class="band white"><div class="wrap split"><!--hold--><div><h2>What courts began to ask in 2026</h2><p>These are trial-level rulings, and courts do not all agree. Our guide explains the rulings and links to the orders.</p><p><a href="when-ai-opens-your-files.html">Read “When AI opens your files”</a></p></div>{rows([('What was the AI allowed to open?', 'In a Kansas case, letting an AI agent work in a folder counted as “submitting” the documents in it.'), ('Can the other side ask for your AI chats?', 'They can ask. Courts have split on what must be handed over.'), ('What do you have to keep?', 'In a Florida case, a judge ordered a consent so that AI companies could report whether chats had been deleted.')])}<!--/hold--><!--live--><div><h2>Three questions to settle early</h2><p>They are easier to answer on a quiet day than in the first week of a dispute.</p></div>{rows([('What was the AI allowed to open?', 'The folders, mail and shared drives each tool can reach, and who approved it.'), ('Which chats and logs exist?', 'Where each tool keeps them, on whose account, and for how long.'), ('Who may change or delete them?', 'One named person, who speaks to your lawyer first.')])}<!--/live--></div></section>
<section class="band"><div class="wrap"><h2>Our part, and your lawyer’s part</h2><p class="intro">Botformed is not a law firm and does not give legal advice. We work on the technical side: tools, settings, records. Your lawyer decides what the law requires. If a dispute is already expected, we work only through your lawyer.</p><div class="two"><div><h3>We can</h3><ul><li>List the AI tools and where their records sit</li><li>Explain how a tool handles your data</li><li>Show your administrator which settings control access and retention</li><li>Prepare a technical checklist for a legal hold</li></ul></div><div><h3>Your lawyer decides</h3><ul><li>When the duty to preserve records has begun</li><li>What must be kept or handed over</li><li>What a legal hold notice says</li><li>Whether something is privileged or a trade secret</li></ul></div></div></div></section>'''
    + rulings.section('law')
    + cta('Is a dispute already under way?', 'Then please speak to your lawyer first. We work only through your lawyer.', 'Contact us', 'contact.html'))

PAGES['science'] = dict(title='Science and IP', desc='Use AI on research while protecting secrets, ownership and proven results.',
    body=hero('Use AI on research without giving the research away', 'Research files mix trade secrets, proven results and early guesses. An AI tool treats them all the same unless someone sorts them first.', pic('in-the-archive', 'Illustration: an engineer with a laptop looks up at shelves of files.', 1200, 445, True))
    + f'''<section class="band white"><div class="wrap split"><div><h2>Three levels of information</h2><p>We ask one question of every kind of file: if this leaked, what would it cost? The answer decides which AI may read it.</p></div>{rows([('Open', 'Public papers, marketing, templates. An approved cloud AI tool is usually suitable.'), ('Internal', 'Reports, customer lists, supplier terms, process data. A business account, access by role, and a log.'), ('Crown jewels', 'Formulas, recipes, designs, failed experiments. Kept apart, often on your own computers, with each use approved.')])}</div></section>
<section class="band"><div class="wrap split"><div><h2>Sources are not all equal</h2><p>A patent, a peer-reviewed paper, a supplier’s brochure and an old lab notebook can disagree. Some may be wrong.</p></div><div><p>We help your team rank its sources by reliability, so an AI answer shows where it came from and how far to trust it.</p><p>Then we test it, using questions to which your experts already know the answers.</p><p><a href="services.html#research">See the research workspace</a></p></div></div></section>
<section class="band white"><div class="wrap split"><div><h2>Who will own the result?</h2><p>Settle this before the work starts. Your lawyer decides the legal part. We show what the tools do and what record they leave.</p></div>{rows([('Inventions', 'Keep unpublished inventions out of AI tools until your patent lawyer agrees. Record who contributed what.'), ('Text, pictures and code', 'Keep a note of what a person wrote, chose or changed. Ownership can depend on it.'), ('Secrets', 'Read the tool’s terms before anything confidential goes in, and write down which tools are approved.'), ('Other people’s material', 'Know where your data came from before you train or adjust a model with it.')])}</div></section>'''
    + rulings.section('science')
    + cta('Which of your files should an AI never open?', 'If nobody has written that list, it is a good place to start.'))

PAGES['management'] = dict(title='Corporate governance', desc='AI for boards and management: which tools, which data, whose approval, on one page.',
    body=hero('Which AI tools, which data, whose approval', 'You do not need to become an AI expert. You need a page you can read, and a person responsible for each line on it. So does your board.', pic('handing-over-the-memo', 'Illustration: a chief executive hands a thick memo to her general counsel.', eager=True))
    + f'''<section class="band white"><div class="wrap"><h2>The one-page report</h2><p class="intro">An invented example. Yours would list your own tools.</p><div class="scroll" tabindex="0" role="region" aria-label="Example report"><table><thead><tr><th>Tool</th><th>What it can open</th><th>Approved by</th><th>Records kept</th><th>To do</th></tr></thead><tbody>
<tr><td>Office assistant</td><td>Mail and shared drives</td><td>Head of IT</td><td>Set by policy</td><td>Remove finance folder</td></tr>
<tr><td>Research assistant</td><td>Published papers only</td><td>Head of R&amp;D</td><td>One year</td><td>None</td></tr>
<tr><td>Personal chatbot accounts</td><td>Whatever staff paste in</td><td>Nobody</td><td>Unknown</td><td>Replace with a business account</td></tr></tbody></table></div></div></section>
<section class="band"><div class="wrap split"><div><h2>Decisions that belong to you</h2></div><ul class="receive"><li>Which information no AI tool may see</li><li>Who may connect a new tool to company files</li><li>How long AI records are kept, with your lawyer’s advice</li><li>Who answers when a customer or board member asks</li></ul></div></section>
<section class="band white"><div class="wrap split"><div><h2>Five questions for the next board meeting</h2><p>Among the S&amp;P 100, 54% of companies described board oversight of AI in their 2025 proxy statements. <a href="https://corpgov.law.harvard.edu/2026/03/11/us-ai-oversight-through-three-lenses-investor-expectations-the-sp-100-and-company-specific-analysis/">Source: Glass Lewis, March 2026</a>.</p></div><ul class="receive"><li>Who on the board or a committee looks after AI?</li><li>Which decisions about people does software make or prepare?</li><li>What have we told investors and customers about our AI, and can we support it?</li><li>What would we want to be told the same day?</li><li>Do directors put board papers into their own AI tools?</li></ul></div></section>'''
    + rulings.section('governance')
    + cta('Start with a 90-minute briefing', 'It covers what the tools can open, what they keep and which decisions are yours.', 'Ask about a briefing', 'contact.html'))

PAGES['services'] = dict(title='Services', desc='The AI check, AI records and dispute readiness, a research workspace, monthly oversight and management briefings.',
    body=f'<section class="page-top"><div class="wrap"><h1>Services</h1><p class="lede">Start with the AI check if you are not sure what you need. Each piece of work has a written scope and a fee agreed before it begins.</p></div></section><section class="band white"><div class="wrap">{SERVICES_HTML}</div></section>'
    + cta('Not sure which one fits?', 'Describe your situation in a few general lines and we will suggest a starting point.', 'Contact us', 'contact.html'))

PAGES['what-to-expect'] = dict(title='What to expect', desc='How work with Botformed runs, from the first message to the final report.',
    body=hero('What to expect', 'How the work runs, from your first message to the final report.', pic('reading-the-screen', 'Illustration: two colleagues look at a laptop screen together.', eager=True))
    + '''<section class="band white"><div class="wrap"><ol class="steps">
<li><h2>You write to us</h2><p>A few general lines are enough. We aim to reply within two working days.</p></li>
<li><h2>We talk</h2><p>A short call to understand what you need. We also check that we have no conflict of interest, and ask whether a legal dispute is under way.</p></li>
<li><h2>We agree in writing</h2><p>The scope, the fee, the dates and how your information will be handled. No work starts before both sides sign.</p></li>
<li><h2>We do the work with your team</h2><p>We need one contact person and time with the people who run your systems. We ask for the least access that will do the job.</p></li>
<li><h2>You receive the report</h2><p>Plain English, in order of importance, with a call to go through it. You decide what happens next.</p></li></ol></div></section>'''
    + cta('Ready to start?', 'Tell us where you are.', 'Contact us', 'contact.html'))

PAGES['guides'] = dict(title='Guides', desc='Plain-English guides to using AI with confidential information.',
    body=f'''<section class="page-top"><div class="wrap"><h1>Guides</h1><p class="lede">Plain-English reading for people who are responsible for how their company uses AI.</p></div></section><section class="band white"><div class="wrap guides">
<a href="checklist.html"><h2>Ten questions about your company’s AI</h2><p>Answer them in five minutes and get a list of what to fix first. Your answers stay on your own device.</p></a>
<!--hold--><a href="newsletter.html"><h2>One ruling, four readers</h2><p>Our newsletter: one AI ruling at a time, and what it means for business, science, the board and the lawyer.</p></a>
<a href="ai-rulings.html"><h2>AI in U.S. courts: the map</h2><p>Where federal and state rulings stand on AI chats, confidential files, experts, court filings and ownership.</p></a>
<a href="when-ai-opens-your-files.html"><h2>When AI opens your files</h2><p>What U.S. courts began to decide in 2026 about AI agents, AI chats and what you have to keep.</p></a>
<a href="2026-court-rulings-on-ai.html"><h2>Four 2026 rulings on AI and company information</h2><p>Trade secrets, legal questions, a chief executive’s chats and a shared folder, with a question from each for your own company.</p></a><!--/hold-->
<a href="https://www.linkedin.com/pulse/real-case-can-still-wrong-answer-grounding-ai-law-botformed-qgnoc/"><h2>A real case can still be the wrong answer</h2><p>How legal AI goes wrong, and what courts expect from anyone who uses it. Published on LinkedIn.</p></a>
</div></section>''')

PAGES['checklist'] = dict(title='Ten questions about your company’s AI', desc='Ten questions to find out what your AI tools can open, what they keep and who checks the results.',
    body=f'<section class="page-top"><div class="wrap narrow"><h1>Ten questions about your company’s AI</h1><p class="lede">Answer as well as you can. “Not sure” is a useful answer.</p><p>Your answers stay in this browser. Nothing is sent to us or saved.</p></div></section><section class="band white"><div class="wrap narrow">{CHECKLIST}{SHARE}</div></section>')

SOURCES = [
    ('Airbnb v. Tillman, D. Kan., December 2, 2026', 'https://jlellis.net/wp-content/uploads/2026/12/AirBNB-case-1.pdf'),
    ('United States v. Heppner, S.D.N.Y., February 17, 2026', 'https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf'),
    ('Tate Group v. Legacy Automotive Capital, Texas Business Court, June 3, 2026 (not final)', 'https://jlellis.net/wp-content/uploads/2026/07/Tate_Group_v._LEgacy_USA_3_June_2026.pdf'),
    ('Shealy v. Seaside Investments, Massachusetts Superior Court, June 2026', 'https://jlellis.net/wp-content/uploads/2026/07/SHEALY.pdf'),
    ('Fontainebleau v. Botach, S.D. Fla., October 21, 2026', 'https://www.damiencharlotin.com/documents/3309/2026-10-21-fontainebleau-florida-hotel-v-botach.pdf'),
    ('The same Florida case, November 6, 2026', 'https://storage.courtlistener.com/recap/gov.uscourts.flsd.682106/gov.uscourts.flsd.682106.322.0.pdf'),
    ('K&amp;L Gates on AI content and discovery, February 12, 2026', 'https://www.klgates.com/thought-leadership/Litigation-Minute-Is-AI-Generated-Content-Discoverable-What-Companies-Need-to-Know-in-2026-2-12-2026'),
    ('Damien Charlotin’s list of AI discovery rulings', 'https://www.damiencharlotin.com/ai-discovery/'),
]
# hold=True: shown on staging only, until Elena releases it. Remove it to publish the page.
PAGES['when-ai-opens-your-files'] = dict(hold=True, title='When AI opens your files', desc='What U.S. courts began to decide in 2026 about AI agents, AI chats and what you have to keep.',
    body=f'''<article class="wrap prose page-top"><h1>When AI opens your files</h1><p class="lede">AI made your work faster. In a lawsuit, who gets to read what you gave it?</p>
{pic('stop-before-you-delete', 'Illustration: a chief executive reaches for a laptop and her analyst raises a hand to stop her.', eager=True)}
<p>People who used to paste a paragraph into a chatbot now connect a folder, a project or a shared drive. An AI agent then opens files by itself. You have not read them all.</p>
<p>In 2026 courts began to answer three questions about this, one case at a time.</p>
<h2>What was the AI allowed to open?</h2>
<p><strong>Kansas, December 2.</strong> A man without a lawyer kept Airbnb’s confidential documents in a case folder on his own computer and let an AI agent work in that folder. He said he had uploaded nothing. The judge ruled that giving the agent access was “submitting” the documents under the court’s order. He could not say which files it had opened. He has asked for a review.</p>
<h2>Can the other side ask for your AI chats?</h2>
<p>They can ask. Courts have split on what is protected.</p>
<ul><li><strong>Not protected:</strong> a New York federal court and a Massachusetts state court, where no lawyer had directed the AI use.</li><li><strong>Protected in part:</strong> a Texas court. The ruling is not final.</li><li><strong>Protected, with limits:</strong> courts in Colorado, Maryland and New York State, for people preparing their own case without a lawyer.</li></ul>
<p>Asking for everything did not work. In a Florida case the judge allowed requests for chats about the opposing hotel, its people and its lawyers, and refused requests for every chat about the lawsuit, the court’s orders or the judges.</p>
<h2>What do you have to keep?</h2>
<p>In the same Florida case, the judge ordered a consent so that AI companies could report whether chats had been deleted. The court made no finding that any were.</p>
<p>The law firm K&amp;L Gates advises treating relevant AI prompts, answers and logs like any other electronic record: open to discovery, and to be kept once a dispute is expected.</p>
<h2>Four steps before you connect an AI agent</h2>
<ol><li><strong>Connect less.</strong> One matter, one workspace.</li><li><strong>Know what is inside.</strong> Whose documents are these, and what was promised when they arrived?</li><li><strong>Read the tool’s terms.</strong> Look for training, sharing and deletion.</li><li><strong>Keep a record of what it could open.</strong></li></ol>
<h2>Sources</h2><ul class="sources">{''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOURCES)}</ul>
<p class="hint">These are trial-level rulings and do not bind other courts. The steps are our own summary, not an official standard. This is general information, not legal advice. Last checked December 25, 2026.</p>{SHARE}</article>''')

PAGES['2026-court-rulings-on-ai'] = dict(hold=True, title='Four 2026 rulings on AI and company information', desc='Four U.S. decisions from 2026 on AI and company information, and a question from each for your own company.',
    md='guide-2026-court-rulings-on-ai.md', after=SHARE)

PAGES['newsletter'] = dict(hold=True, title='One ruling, four readers', desc='The Botformed newsletter: one AI ruling at a time, read for business, for science and IP, for the board and for the lawyer.',
    body=f'''<section class="page-top"><div class="wrap"><h1>One ruling, four readers</h1><p class="lede">A court decides something about AI. A sales director, a research director, a board member and a lawyer each need something different from it. Our newsletter takes one ruling at a time and answers all four, in plain English.</p></div></section>
<section class="band white"><div class="wrap forms"><div><h2>A sample issue</h2><p class="hint">Airbnb, Inc. v. Tillman. Federal trial-level court in Kansas, December 2, 2026.</p>
<p>A man without a lawyer let an AI program read the other side’s confidential files. He argued that the files never left his computer, so nothing had been uploaded. The judge found that this broke the court’s confidentiality order, because he had not given the required notice first. The judge refused to ban all AI use in the case, and said it was not clear that any actual harm had resulted.</p>
{rows([('Business', 'Your customers’ and suppliers’ papers may come with a promise about who can read them. Does that promise cover an AI program?'), ('Science and IP', 'A partner’s data often sits in the same folder as your own. Which of the two can your AI tools open?'), ('The board', 'Who approves the connection of an AI tool to company files, and where is that written down?'), ('The lawyer', 'The order asked for notice before confidential papers went to an AI tool. Do your own orders and agreements say anything about tools that read files where they are?')])}
<p><a href="ruling-kansas-ai-agent-folder.html">Read our summary of the ruling</a></p><p class="hint">General information, not legal advice. <a href="disclaimer.html">Read the disclaimer</a>.</p></div>
<div><h2>Get it by email</h2><p>It is free.</p>{NEWS_FORM}</div></div></section>''')

PAGES['about'] = dict(title='About', desc='Botformed is a consultancy that sets up AI for companies with confidential information.',
    body='''<section class="page-top"><div class="wrap"><h1>About Botformed</h1><p class="lede">We are a small consultancy in Boston. We help companies use AI on serious work and stay able to explain what it did.</p></div></section>
<section class="band white"><div class="wrap"><h2>How we work</h2><div class="three"><div><h3>Nothing to sell you</h3><p>We do not sell hardware, licenses or models, and we take no commission on what we recommend.</p></div><div><h3>Clear limits on your data</h3><p>We agree in writing what we may see, where our notes are kept and when they are deleted.</p></div><div><h3>The least access</h3><p>We ask only for the access that will do the job, and for no longer than needed.</p></div></div></div></section>
<section class="band"><div class="wrap split"><h2>What we are not</h2><div><p>Botformed is not a law firm, and nothing we write is legal advice. For legal decisions you need a lawyer, and we are glad to work alongside yours. Our <a href="disclaimer.html">disclaimer</a> says how we prepare what we publish, and what it cannot do for you.</p></div></div></section>''' + cta('Talk to us', 'We aim to reply within two working days.', 'Contact us', 'contact.html'))

PAGES['contact'] = dict(title='Contact', desc='Write to Botformed or request the two-week AI check.',
    body=f'''<section class="page-top"><div class="wrap"><h1>Contact</h1><p class="lede">We aim to reply within two working days. You can also write to <a href="mailto:info@botformed.com">info@botformed.com</a>.</p></div></section>
<section class="band white"><div class="wrap forms"><div id="write"><h2>Send a message</h2>{CONTACT_FORM}</div><div id="ai-check"><h2>Request the AI check</h2>{CHECK_FORM}</div></div></section>''')

for slug, title, desc in [
    ('privacy', 'Privacy notice', 'What Botformed collects through this site, why, and who else handles it.'),
    ('terms', 'Website terms', 'The terms for using botformed.com.'),
    ('disclaimer', 'Disclaimer', 'What Botformed’s information is, how it is prepared, and why you should not rely on it alone.'),
    ('accessibility', 'Accessibility', 'Our accessibility goal, and how to tell us when something does not work.')]:
    PAGES[slug] = dict(title=title, desc=desc, md=slug + '.md', legal=True)

PAGES['404'] = dict(title='Page not found', desc='This page does not exist.',
    body='<section class="page-top"><div class="wrap"><h1>This page does not exist</h1><p class="lede">The address may have changed. <a href="index.html">Go to the home page</a> or <a href="contact.html">contact us</a>.</p></div></section>')

# The AI rulings map (data and words in rulings.py). Staging only until Elena releases it.
rulings.add(PAGES, SHARE)
