"""The AI rulings map: one entry per ruling or rule. Add a new ruling at the top of ENTRIES, then run build.py.

slug, date (YYYY-MM-DD or YYYY-MM), level ('federal'/'state'), kind ('ruling'/'rule'), states (map), topic, court, case,
head (the finding in one sentence), result (short label), what, decided, open, ask (a question for a company), src [(label, url)]
"""
import re
import json
import sys
from datetime import date
from pathlib import Path

UPDATED = 'January 2, 2027'
CITE = {  # full citation for every ruling, shown on its page (no links to legal databases)
    'ai-art-copyright': 'Allen v. Perlmutter, Case No. 1:24-cv-02665-WJM, United States District Court for the District of Colorado, December 31, 2026',
    'florida-claude-chats': 'Tavares v. Pazinatto, Adversary No. 26-01114-CAP, Bankruptcy Case No. 25-22823-CAP, Docket No. 76, United States Bankruptcy Court for the Southern District of Florida, signed December 29, 2026, entered December 30, 2026',
    'florida-expert-ai-outputs': 'In re MKZ Distribution LLC, Case No. 26-19255, United States Bankruptcy Court for the Southern District of Florida, December 14, 2026',
    'maryland-ai-chats': 'Holmes v. NewRez, LLC, Case No. 1:25-cv-03238-BAH, 2026 WL 3782002, United States District Court for the District of Maryland, December 8, 2026',
    'ohio-ai-ban-case': 'Rapport v. Chapiro, Case No. 1:25-cv-02071, United States District Court for the Northern District of Ohio, December 7, 2026',
    'kansas-ai-agent-folder': 'Airbnb, Inc. v. Tillman, Case No. 2:25-cv-02702, United States District Court for the District of Kansas, December 2, 2026',
    'connecticut-expert-prompts': 'Conservation Law Foundation, Inc. v. Equilon Enterprises LLC, Case No. 3:21-cv-00933 (VDO), 2026 WL 3571573, United States District Court for the District of Connecticut, November 20, 2026',
    'nevada-expert-must-say': 'Smothermon v. Hodge, Case No. 2:25-cv-01858-APG-BNW, United States District Court for the District of Nevada, November 16, 2026',
    'florida-ai-subpoenas': 'Fontainebleau Florida Hotel, LLC v. Jacob, Case No. 1:25-cv-20251, 2026 WL 3151630, United States District Court for the Southern District of Florida, October 21, 2026',
    'nevada-expert-prompts': 'Villanueva v. Las Vegas Metropolitan Police Department, Case No. 2:24-cv-00125, United States District Court for the District of Nevada, September 29, 2026',
    'colorado-ai-terms': 'Dunn v. LexisNexis Risk Solutions, Inc., Case No. 1:26-cv-01249-GPG-MDB, United States District Court for the District of Colorado, August 31, 2026',
    'pennsylvania-claude-sealing': 'Fry v. Fry, Case No. 2:26-cv-03469-KSM, United States District Court for the Eastern District of Pennsylvania, August 27, 2026',
    'massachusetts-chatgpt-partner': 'Shealy v. Seaside Investments, LLC, Civil Action No. 2684CV00799-BLS2, Massachusetts Superior Court, Suffolk County, June 2026',
    'new-york-openai-subpoena': 'Assini v. Hayward, Index No. 607683/2024, 2026 NY Slip Op 26086, Supreme Court of the State of New York, Nassau County, June 4, 2026',
    'texas-business-court-chat-log': 'Tate Group Automotive, LLC v. Legacy Automotive Capital, LLC, Cause No. 25-BC11B-0020, Business Court of Texas, Eleventh Division, June 3, 2026',
    'michigan-chatgpt-deposition': 'Jones v. Delta Air Lines, Inc., Case No. 2:24-cv-11224, United States District Court for the Eastern District of Michigan, April 22, 2026',
    'colorado-name-the-tool': 'Morgan v. V2X, Inc., Case No. 1:25-cv-01991-SKC-MDB, 2026 WL 864223, United States District Court for the District of Colorado, March 30, 2026',
    'kansas-open-closed-ai': 'Jeffries v. Harcros Chemicals Inc., Case Nos. 2:25-cv-02352-KHV-ADM and 25-2569-KHV-ADM, United States District Court for the District of Kansas, March 25, 2026',
    'new-york-heppner': 'United States v. Heppner, Case No. 1:25-cr-00503, 820 F. Supp. 3d 292, United States District Court for the Southern District of New York, February 17, 2026',
    'michigan-tool-not-person': 'Warner v. Gilbarco, Inc., Case No. 2:24-cv-12333, 820 F. Supp. 3d 629, United States District Court for the Eastern District of Michigan, February 10, 2026',
}
TOPICS = {
    'harm': ('AI that causes harm', 'Who answers when an AI product hurts someone or says something false?'),
    'price': ('AI that sets prices', 'May competitors use the same pricing software?'),
    'decide': ('AI that decides about people', 'May software reject a job applicant or an insurance claim?'),
    'listen': ('AI that listens', 'Must people agree before an AI tool records or transcribes them?'),
    'agents': ('AI agents', 'What may an AI assistant do on someone else’s website?'),
    'claims': ('What companies say about AI', 'When do claims about AI mislead investors?'),
    'chats': ('AI chats as evidence', 'Can the other side ask for what you typed into an AI tool?'),
    'files': ('Confidential files', 'What happens when confidential papers go into an AI tool?'),
    'experts': ('Experts', 'Does an expert witness have to show how AI was used?'),
    'filing': ('Court filings', 'May AI be used to write what is filed in court, and must anyone be told?'),
    'owner': ('Copyright and voices', 'Who owns what the AI made, and what may it learn from?'),
    'justice': ('Software in criminal cases', 'May the police and judges rely on risk scores, DNA software and license plate cameras?'),
    'school': ('Schools and universities', 'What can a school do when it thinks that a student used AI?'),
    'work': ('AI at work', 'May an employer watch, record or score people with AI?'),
    'secrets': ('Trade secrets', 'Who may take, copy or upload a company’s secret AI know-how?'),
    'names': ('Names and brands', 'Who may use “AI” words and look-alike names?'),
    'company': ('Contracts and competition', 'Who owes what in deals, insurance and markets built around AI?'),
    'calls': ('Robocalls', 'May a machine voice call you?'),
    'center': ('Data centers', 'Who decides where the buildings that run AI may go?'),
    'feeds': ('Algorithms that recommend', 'Is a site responsible for what its algorithm chooses to show?'),
    'evidence': ('Images, faces and phone data', 'How do courts treat AI pictures, AI video, face matching and phone data?'),
}
AREAS = {  # area of law: what kind of case it was. Checked against each opinion or docket, January 2, 2027
    'copyright': ('Copyright', 'What AI may learn from, and who owns what it makes.',
        'ai-art-copyright second-circuit-raw-story third-circuit-ross ninth-circuit-github supreme-court-cox dc-circuit-thaler california-anthropic-books california-meta-books california-image-generators new-york-chatgpt-logs new-york-cloned-voices new-york-cohere-summaries massachusetts-suno new-york-reddit-perplexity california-notebooklm-voice california-getty-watermarks california-minimax-studios'),
    'criminal': ('Criminal law', 'Police work, charges, trials and sentencing.',
        'supreme-court-chatrie new-jersey-facial-recognition colorado-ai-images arizona-ai-victim-video georgia-prosecutor-ai new-mexico-fake-witnesses new-york-heppner rule-oklahoma kentucky-face-match-arrest missouri-face-match-gatlin sixth-circuit-woodruff seventh-circuit-anderegg iowa-deepfake-claim ohio-coleman wisconsin-loomis third-circuit-dna-software'),
    'work': ('Work and employment', 'Employees against employers: discrimination, pay and dismissal.',
        'eleventh-circuit-akerlund fourth-circuit-nwaubani michigan-chatgpt-deposition colorado-name-the-tool michigan-tool-not-person california-noland california-workday-hiring mississippi-invented-testimony texas-goodyear-brief michigan-sirius-hiring illinois-scott'),
    'business': ('Business, money and property', 'Contracts, loans, investors, bankruptcy, trademarks and rent.',
        'florida-claude-chats florida-expert-ai-outputs maryland-ai-chats ohio-ai-ban-case kansas-ai-agent-folder texas-business-court-chat-log new-york-openai-subpoena massachusetts-chatgpt-partner new-york-letennier dc-court-of-appeals-brief connecticut-chatgpt-editing fifth-circuit-fletcher colorado-ai-terms new-york-telus-ai-claims new-york-cvs-ai-denials california-dejesse dc-chegg-ai-overviews new-jersey-innodata missouri-ideas-chatgpt tennessee-realpage puerto-rico-soccer south-carolina-copilot utah-name-your-helpers delaware-leiske third-circuit-hotel-prices ninth-circuit-hotel-prices indiana-wilcox tennessee-harding-place pennsylvania-saber utah-garner virginia-lpc washington-peter-pan kansas-lingle north-carolina-realpage dc-google-remedies california-multiplan'),
    'public': ('Government, safety and environment', 'Cases about agencies, cities, police conduct, state laws and pollution.',
        'fifth-circuit-judge-ai-errors eighth-circuit-american-tripoli third-circuit-mccarthy sixth-circuit-whiting nevada-expert-prompts connecticut-expert-prompts kansas-open-closed-ai oregon-doiban minnesota-xai-nudify louisiana-mandeville north-carolina-ai-certificate south-dakota-43-pages new-york-adelphi-student'),
    'family': ('Family and inheritance', 'Divorce, children, separating couples and family trusts.',
        'nebraska-no-lawyer-ai pennsylvania-claude-sealing california-fake-cases-in-order alabama-appeal-dismissed new-york-video-proof nebraska-prososki arkansas-ward-prompts west-virginia-parents hawaii-bryan missouri-schnell'),
    'immigration': ('Immigration', 'People asking to stay in the United States.',
        'first-circuit-molina-diaz ninth-circuit-suspension seventh-circuit-perez-castillo'),
    'privacy': ('Privacy and computer access', 'Recording, listening in, and entering someone else’s website.',
        ' california-otter-notetaker california-google-call-center ninth-circuit-amazon-perplexity california-conversenow-pizza seventh-circuit-clearview ninth-circuit-facebook-faces'),
    'injury': ('Injury, health and insurance', 'Accidents, medical care and denied health claims.',
        ' california-cigna-algorithm texas-epic-ai-limits new-york-landberg florida-character-ai washington-gemini-not-product california-lyons-openai florida-tesla-autopilot minnesota-unitedhealth-ai kentucky-humana-ai wyoming-walmart-inhouse-ai maine-hyde-school michigan-barber'),
    'reputation': ('Reputation', 'Defamation: someone says that false statements harmed their name.',
        'florida-ai-subpoenas nevada-expert-must-say tenth-circuit-lichfield illinois-google-ai-overview georgia-walters-openai tennessee-ai-videos-coach'),
    'rules': ('Court rules', 'Not cases. Rules on using AI, for everyone who files papers in that court.', ''),
}
# Four ways into the map, one for each section of the website. Order: name, section page, one sentence, AI questions (TOPICS), rulings shown on the section page.
VIEWS = {
    'business': ('Business', 'business', 'Buying, selling and using AI: prices, hiring tools, customers, suppliers and names.',
        'price agents listen claims company names files harm calls feeds center work decide',
        'third-circuit-hotel-prices california-workday-hiring ninth-circuit-amazon-perplexity california-otter-notetaker'),
    'science': ('Science and IP', 'science', 'Who owns what AI helps to make, what it may learn from, and what happens to secrets. Patent cases will come later.',
        'owner secrets names files experts',
        'missouri-ideas-chatgpt dc-circuit-thaler third-circuit-ross california-anthropic-books'),
    'governance': ('Corporate governance', 'management', 'What a board and management may have to explain: promises to investors, decisions about people, and records.',
        'claims decide work chats files harm school',
        'new-york-cvs-ai-denials minnesota-unitedhealth-ai texas-business-court-chat-log illinois-google-ai-overview'),
    'law': ('Law and disputes', 'law', 'For lawyers and for anyone in a dispute: court filings, chats as evidence, experts and confidential files.',
        'filing chats files experts evidence justice',
        'kansas-ai-agent-folder florida-expert-ai-outputs new-york-heppner fifth-circuit-fletcher'),
}
assert {q for v in VIEWS.values() for q in v[3].split()} == set(TOPICS)
LATER = {'federal-circuit-machine-learning', 'federal-circuit-ai-inventor'}  # patents: kept here for a later version of the map
NAMES = dict(AL='Alabama', AK='Alaska', AZ='Arizona', AR='Arkansas', CA='California', CO='Colorado', CT='Connecticut', DE='Delaware', DC='District of Columbia', FL='Florida', GA='Georgia', HI='Hawaii', ID='Idaho', IL='Illinois', IN='Indiana', IA='Iowa', KS='Kansas', KY='Kentucky', LA='Louisiana', ME='Maine', MD='Maryland', MA='Massachusetts', MI='Michigan', MN='Minnesota', MS='Mississippi', MO='Missouri', MT='Montana', NE='Nebraska', NV='Nevada', NH='New Hampshire', NJ='New Jersey', NM='New Mexico', NY='New York', NC='North Carolina', ND='North Dakota', OH='Ohio', OK='Oklahoma', OR='Oregon', PA='Pennsylvania', RI='Rhode Island', SC='South Carolina', SD='South Dakota', TN='Tennessee', TX='Texas', UT='Utah', VT='Vermont', VA='Virginia', WA='Washington', WV='West Virginia', WI='Wisconsin', WY='Wyoming', PR='Puerto Rico', VI='U.S. Virgin Islands', GU='Guam', MP='Northern Mariana Islands')


def R(slug, day, level, states, topic, court, case, result, head, what, decided, open_, ask, src, kind='ruling'):
    return dict(slug=slug, date=day, level=level, states=states.split(), topic=topic, court=court, case=case, result=result,
                head=head, what=what, decided=decided, open=open_, ask=ask, src=src, kind=kind)


TRIAL = 'This is a trial-level decision. Other courts do not have to follow it.'
ENTRIES = [
R('ai-art-copyright', '2026-12-31', 'federal', 'CO', 'owner', 'U.S. District Court, Colorado', 'Allen v. Perlmutter', 'Registration refused',
  'Writing prompts did not make this artist the author of an AI picture',
  'An artist used Midjourney to make “Théâtre D’opéra Spatial” and then edited it in Photoshop. The Copyright Office refused to register the picture as he submitted it, and he went to court.',
  'The judge upheld the refusal. Copyright needs a human author, and on this record the artist’s prompts did not make him the author of the parts Midjourney generated. He had declined to exclude those parts from his claim.',
  'The judge did not say that work made with AI can never be protected, or how much human work is enough. Whether the Photoshop edits could be protected on their own was also left open.',
  'If your designs or texts were made with AI, can you show which parts a person created?',
  []),
R('florida-claude-chats', '2026-12-29', 'federal', 'FL', 'chats', 'U.S. Bankruptcy Court, Southern District of Florida', 'Tavares v. Pazinatto', 'Mostly protected',
  'A man without a lawyer kept most of his AI chats private',
  'A defendant without a lawyer used Claude and ChatGPT to translate papers, understand procedure and organize his defense. The other side asked for all of those exchanges.',
  'The judge said the chats were not covered by attorney-client privilege, because an AI tool is not a lawyer. But notes, analysis and drafts prepared to defend the case were protected as work product, meaning material prepared for a lawsuit. He had to hand over the translations, identify certain uploaded files and keep all of his AI exchanges.',
  'The judge did not decide what would happen if he offers AI-generated material as evidence.',
  'Would your people know that AI exchanges may have to be kept once a dispute begins?',
  []),
R('florida-expert-ai-outputs', '2026-12-14', 'federal', 'FL', 'experts', 'U.S. Bankruptcy Court, Southern District of Florida', 'In re MKZ Distribution LLC', 'Partly handed over',
  'An expert had to show the AI results he reviewed, even those he did not use',
  'An expert witness used AI tools while forming his opinions in a bankruptcy case. The other side asked to see that work.',
  'The judge ordered a list of everything uploaded to the AI, and every AI answer with facts, data or analysis that the expert had reviewed. Prompts telling the tool to calculate, sort or select data were also covered. Draft text of the opinions could be held back if it was listed.',
  'The judge called the rules on an expert’s prompts “unsettled”, and reserved the question of how much the expert’s opinion is worth.',
  'If you hire an expert, have you agreed how AI use will be recorded?',
  []),
R('maryland-ai-chats', '2026-12-08', 'federal', 'MD', 'chats', 'U.S. District Court, Maryland', 'Holmes v. NewRez, LLC', 'Protected, with a list',
  'AI chats prepared for a lawsuit can stay private, but they must be listed',
  'A company asked a man who was suing it without a lawyer for his AI prompts and the answers he received.',
  'The judge refused the request for chats prepared because of the lawsuit. Putting information into an AI tool did not mean that the other side was likely to get it. The man still had to identify what he was holding back, so that the company could challenge it.',
  TRIAL, 'Could you list your AI exchanges about a matter if a court asked for the list?',
  []),
R('ohio-ai-ban-case', '2026-12-07', 'federal', 'OH', 'filing', 'U.S. District Court, Northern District of Ohio', 'Rapport v. Chapiro', 'Filing struck',
  'Under a judge’s AI ban, careful review was no excuse',
  'A client used AI to prepare a 222-page filing. His lawyer signed it and submitted it to a judge who bans AI in filings.',
  'The judge struck the filing for breaking the page limit. The judge also said that the AI ban has no exception for filings that a lawyer says were reviewed. The lawyer must explain why he should not be penalized.',
  'No penalty has been decided. The hearing was moved to March 23, 2027.',
  'Does your lawyer know which of your drafts were written with AI?',
  []),
R('kansas-ai-agent-folder', '2026-12-02', 'federal', 'KS', 'files', 'U.S. District Court, Kansas', 'Airbnb, Inc. v. Tillman', 'Order broken',
  'Letting an AI tool read files on your own computer can still break a court order',
  'A man without a lawyer let an AI program read the other side’s confidential files. He argued that the files never left his computer, so nothing had been uploaded.',
  'The judge found that this broke the court’s confidentiality order, because he had not given the required notice first. He was barred from using AI on those files, had to list what the AI had seen, and must pay part of the other side’s costs.',
  'The judge refused to ban all AI use in the case, and said it was not clear that any actual harm had resulted.',
  'Which folders can your AI tools open right now, and does a contract or court order limit any of them?',
  []),
R('connecticut-expert-prompts', '2026-11-20', 'federal', 'CT', 'experts', 'U.S. District Court, Connecticut', 'Conservation Law Foundation v. Equilon Enterprises', 'Handed over',
  'An expert’s ChatGPT prompts had to be handed over',
  'A researcher working with an expert witness used ChatGPT to find relevant documents. The team had not kept complete logs, and said that the prompts did not exist.',
  'The judge ordered the prompts produced, because they were part of the basis for the expert’s opinions. Sworn testimony showed that prompts had existed.',
  'A Nevada judge had gone the other way on prompts two months earlier. ' + TRIAL,
  'Do your researchers keep a record of their prompts?',
  []),
R('nevada-expert-must-say', '2026-11-16', 'federal', 'NV', 'experts', 'U.S. District Court, Nevada', 'Smothermon v. Hodge', 'Must answer',
  'An expert’s side must say whether AI was used for the report',
  'One side asked whether the other side’s expert had used AI to prepare his report, and how.',
  'The judge ordered a sworn answer within 14 days. Using a tool to develop an opinion goes to the basis of that opinion. Drafts and talks with the lawyers stay protected.',
  'The order does not say how detailed the answer must be.',
  'Would your expert be comfortable answering that question under oath?',
  []),
R('florida-ai-subpoenas', '2026-10-21', 'federal', 'FL', 'chats', 'U.S. District Court, Southern District of Florida', 'Fontainebleau Florida Hotel, LLC v. Jacob', 'Partly handed over',
  'AI chats about a business dispute were open to the other side',
  'A hotel asked for the defendant’s AI chats, and wanted to ask four AI companies for them as well.',
  'The judge allowed requests for chats about the hotel, its people and its lawyers. Requests for all chats about the lawsuit itself were refused. The hotel could send formal requests to the AI companies. Using AI “does not automatically establish either discoverability or protection.”',
  'The judge did not decide whether the AI companies must comply. Later orders in the same case followed.',
  'Do your people write about customers, rivals or colleagues in a chatbot?',
  []),
R('nevada-expert-prompts', '2026-09-29', 'federal', 'NV', 'experts', 'U.S. District Court, Nevada', 'Villanueva v. Las Vegas Metropolitan Police Department', 'Partly handed over',
  'AI summaries were handed over, but the expert’s prompts stayed private',
  'An expert used ChatGPT to summarize court cases, prepare for questioning and draft his report.',
  'He had to hand over the case summaries, because he had consulted them in forming his opinion. His prompts, his question outline and his drafts were protected, because they would reveal his thinking. ChatGPT “is not a person”, so using it did not give up any protection.',
  'A Connecticut judge later ordered an expert team’s prompts produced. ' + TRIAL,
  'Can your team separate AI output that it relied on from AI output that it only used for drafting?',
  []),
R('colorado-ai-terms', '2026-08-31', 'federal', 'CO', 'files', 'U.S. District Court, Colorado', 'Dunn v. LexisNexis Risk Solutions', 'AI allowed, with limits',
  'Three conditions for using AI on confidential files',
  'Both sides agreed on AI limits for confidential papers, but disagreed on whether each new AI tool needed fresh permission.',
  'The judge kept the agreed conditions: no training on the files, no sharing beyond what the service needs, and the ability to delete. Asking for consent every time a tool changed was unnecessary.',
  'This was a protective order for one case. Other cases use other terms.',
  'Does your AI contract meet all three conditions?',
  []),
R('pennsylvania-claude-sealing', '2026-08-27', 'federal', 'PA', 'files', 'U.S. District Court, Eastern District of Pennsylvania', 'Fry v. Fry', 'Full sealing refused',
  'Papers uploaded to a personal AI account were not fully sealed',
  'A man asked the court to keep documents out of public view. He had uploaded redacted copies to non-business versions of Claude.',
  'The judge refused to seal any document completely, because it had already been given to an AI company whose terms showed that such information was not private. Some redactions were allowed.',
  'The ruling concerned non-business accounts. ' + TRIAL,
  'Do your people use personal AI accounts for company papers?',
  []),
R('massachusetts-chatgpt-partner', '2026-06', 'state', 'MA', 'chats', 'Massachusetts Superior Court, Business Litigation Session', 'Shealy v. Seaside Investments, LLC', 'Handed over',
  'ChatGPT papers made by a helper, without a lawyer, had to be handed over',
  'Before the lawsuit, a man emailed a warning letter and the contract papers to his romantic partner. She put them into ChatGPT and emailed back the documents it wrote. No lawyer was involved.',
  'The judge ordered the ChatGPT material produced. In the judge’s view, AI questions and answers are not protected “unless performed at the direction of counsel”, meaning a lawyer.',
  'The judge set apart earlier cases about people who had no lawyer. ' + TRIAL,
  'Who in your company is asking an AI about a dispute, and did your lawyer ask them to?',
  [('Read the order', 'https://jlellis.net/wp-content/uploads/2026/07/SHEALY.pdf'), ('Read the Nixon Peabody summary', 'https://www.nixonpeabody.com/insights/alerts/2026/07/29/lessons-from-shealy-v-seaside-when-client-ai-use-can-sink-work-product-protection')]),
R('new-york-openai-subpoena', '2026-06-04', 'state', 'NY', 'chats', 'New York State trial court', 'Assini v. Hayward', 'Protected',
  'A New York judge blocked a demand to OpenAI for a man’s chats',
  'One side sent a formal demand to OpenAI for the AI records of a man who was defending himself without a lawyer.',
  'The judge canceled the demand. AI used to prepare a case can be confidential work, and the fact that an AI company collects data does not end that protection by itself.',
  'OpenAI need not respond unless a later order says so. ' + TRIAL,
  'Do you know what your AI vendor does when it receives a legal demand for your data?',
  []),
R('texas-business-court-chat-log', '2026-06-03', 'state', 'TX', 'chats', 'Texas Business Court, Eleventh Division', 'Tate Group Automotive v. Legacy Automotive Capital', 'Mostly protected',
  'A businessman kept most of his ChatGPT exchanges private in Texas',
  'A businessman involved in the case, who is not a lawyer, used ChatGPT and put business documents into it. The other side asked for the exchanges.',
  'The judge read the material privately and protected most of it. Using ChatGPT did not give up the protection. Some pages had to be handed over, and his side had to identify every document from the case that had been shared with ChatGPT.',
  'The order says that it is not final. The judge also recommended that both sides agree on AI terms in their confidentiality order.',
  'If you use AI to prepare for a dispute, do you keep other companies’ papers out of it?',
  [('Read the order', 'https://jlellis.net/wp-content/uploads/2026/07/Tate_Group_v._LEgacy_USA_3_June_2026.pdf'), ('Read the Norton Rose Fulbright summary', 'https://www.nortonrosefulbright.com/en-us/knowledge/publications/7e3f8f46/ai-in-litigation-texas-business-court-finds-ai-chat-log-privileged')]),
R('michigan-chatgpt-deposition', '2026-04-22', 'federal', 'MI', 'chats', 'U.S. District Court, Eastern District of Michigan', 'Jones v. Delta Air Lines', 'AI not allowed',
  'No ChatGPT while answering questions under oath',
  'A woman without a lawyer was using ChatGPT while the airline’s lawyer questioned her under oath.',
  'The judge told her she could not use ChatGPT, another person or any other aid to answer. The case was later dismissed for repeated failures to take part in the exchange of evidence, not for the use of ChatGPT.',
  TRIAL, 'Do your witnesses know that an AI assistant must be switched off during testimony?',
  []),
R('colorado-name-the-tool', '2026-03-30', 'federal', 'CO', 'chats', 'U.S. District Court, Colorado', 'Morgan v. V2X, Inc.', 'Partly protected',
  'AI work was protected, but the name of the tool was not',
  'A man suing without a lawyer used AI in his case. The company wanted to know which tool had received its confidential information.',
  'The judge said his AI work had some protection, but he had to name the tool. Confidential papers could go only to an AI provider bound by contract not to train on them, not to share them, and to delete them on request.',
  'The judge noted that, for now, this rules out most low-cost AI tools for confidential papers.',
  'Could you name every AI tool that has received a customer’s confidential papers?',
  []),
R('kansas-open-closed-ai', '2026-03-25', 'federal', 'KS', 'files', 'U.S. District Court, Kansas', 'Jeffries v. Harcros Chemicals', 'Closed AI only',
  'Closed AI tools were allowed for evidence, open ones were not',
  'In a case against chemical companies, the two sides disagreed on whether papers exchanged as evidence could go into public AI tools.',
  'The judge allowed closed tools that meet security requirements and barred open ones. Information given to an open tool cannot, in practice, be taken back.',
  TRIAL, 'Do you know which of your AI tools count as open, and which as closed?',
  []),
R('new-york-heppner', '2026-02-17', 'federal', 'NY', 'chats', 'U.S. District Court, Southern District of New York', 'United States v. Heppner', 'Not protected',
  'Chats with a public AI tool were not protected, even in a criminal case',
  'A defendant who had lawyers used Claude on his own to work on his case. Prosecutors had seized the exchanges.',
  'The judge said prosecutors could read them. Claude is not a lawyer, the exchanges were not confidential under the company’s terms, and his lawyers had not asked him to use it.',
  'Several later decisions about people without a lawyer went the other way.',
  'Do your people know that asking an AI about a legal problem is not the same as asking a lawyer?',
  []),
R('michigan-tool-not-person', '2026-02-10', 'federal', 'MI', 'chats', 'U.S. District Court, Eastern District of Michigan', 'Warner v. Gilbarco, Inc.', 'Protected',
  'ChatGPT is a tool, not a person, so using it did not give up protection',
  'A company asked a woman who was suing it without a lawyer for everything about her use of AI in the case.',
  'The judge refused. The material was prepared for the lawsuit, and using ChatGPT was not the same as showing it to the other side.',
  TRIAL, 'Would your own AI notes on a dispute be easy to tell apart from ordinary business chats?',
  []),
]


def Q(slug, day, level, states, court, case, result, head, what, decided, open_, src):
    return R(slug, day, level, states, 'filing', court, case, result, head, what, decided, open_, 'Has your lawyer told you whether your court has a rule on AI?', src, 'rule')


ENTRIES += [
Q('rule-california', '2027-01-01', 'state', 'CA', 'California, state law', 'Business and Professions Code, section 6068.1', 'Must tell the court',
  'California lawyers must tell the court when they use AI',
  'The state legislature passed the law in 2026. It took effect on January 1, 2027.',
  'A lawyer who uses generative AI must disclose it to the court for all documents submitted, check the accuracy of what the AI produced, and keep confidential information out of AI systems that are not restricted.',
  'The law does not say what the disclosure must look like, or how much use of AI calls for it. It speaks of attorneys and does not mention people without a lawyer.',
  [('Read the Holland &amp; Knight summary of the law (bill SB 574)', 'https://www.hklaw.com/en/insights/publications/2026/10/california-enacts-rules-governing-lawyers-use-of-generative-ai')]),
Q('rule-texas', '2027-01-01', 'state', 'TX', 'Supreme Court of Texas', 'Rule of Civil Procedure 13 and Appellate Rule 9.1', 'Must check',
  'In Texas, whoever signs stands behind every citation',
  'The Texas Supreme Court approved the change on December 4, 2026, mainly because of improper use of AI. It took effect on January 1, 2027.',
  'The signer represents that the filing was reviewed and its accuracy verified, including that citations, quotations and holdings are not invented.',
  'The rule applies with or without AI, and does not ask anyone to disclose AI use.',
  [('Read the order', 'https://www.txcourts.gov/media/1463808/269092.pdf')]),
Q('rule-oregon', '2027-01-01', 'state', 'OR', 'Oregon Supreme Court and Court of Appeals', 'Appellate Rule 1.40(5)', 'Must check',
  'Oregon’s appeal courts ask signers to certify that nothing is invented',
  'The two courts adopted the rule together. It took effect on January 1, 2027.',
  'A signature certifies that the document has no “fabricated authority”: legal or factual content that is fake, whether AI made it or not.',
  'The rule covers the two appeal courts, not the trial courts.',
  [('Read the order', 'https://www.courts.oregon.gov/rules/ORAP/CJO-26-053-CJO-26-03.pdf')]),
Q('rule-tenth-circuit', '2027-01-01', 'federal', 'CO KS NM OK UT WY', 'U.S. Court of Appeals, Tenth Circuit', 'Tenth Circuit Rule 46.5', 'Must check',
  'A federal appeals court requires a human to check every citation',
  'The court hears appeals from six western states. Its amended rule took effect on January 1, 2027.',
  'A human reviewer must verify that each authority exists and that quotations and citations are accurate. This applies with or without AI.',
  'The rule does not require anyone to disclose AI use. It covers the appeals court, not the trial courts in these states.',
  [('Read the court’s notice of the proposed change', 'https://www.ca10.uscourts.gov/sites/ca10/files/clerk/2027PublicRulesMemo.pdf'), ('Read the Duane Morris summary', 'https://www.duanemorris.com/alerts/tenth_circuit_will_require_human_verification_citations_with_without_ai_1226.html')]),
Q('rule-new-mexico', '2026-12-04', 'state', 'NM', 'Supreme Court of New Mexico', 'AI guidelines for lawyers, Order S-1-AO-2026-00030', 'Must check',
  'New Mexico tells lawyers to verify what AI gives them',
  'The state’s highest court issued guidelines for lawyers in December 2026.',
  'Lawyers must verify legal authorities, citations, quotations and factual assertions. Confidential information should not go into an AI tool that has not been approved for it.',
  'We found no sentence requiring disclosure to the court.',
  [('Read the guidelines', 'https://supremecourt.nmcourts.gov/wp-content/uploads/sites/2/2026/12/Attachment-3-to-Order-No.-S-1-AO-2026-00030-Guidelines-for-the-Use-of-AI-for-Lawyers.pdf')]),
Q('rule-maryland-proposal', '2026-10-20', 'state', 'MD', 'Supreme Court of Maryland', 'Proposed change to Rule 1-311', 'Proposal only',
  'Maryland may ask lawyers to confirm that every authority is real',
  'The court’s Rules Committee recommended the change in October 2026. Comments closed on November 19, 2026.',
  'A lawyer’s signature would confirm the existence and authenticity of each legal authority cited.',
  'This is a proposal. We have not found a decision by the court.',
  [('Read the proposal', 'https://www.mdcourts.gov/sites/default/files/rules/reports/229threport.pdf')]),
Q('rule-texas-federal-judge', '2026-09-01', 'federal', 'TX', 'U.S. District Court, Northern District of Texas', 'Judge Boyle’s requirements', 'AI text banned',
  'One federal judge in Texas bans AI text in filings',
  'The requirement took effect on September 1, 2026, and applies in this judge’s cases.',
  'No text generated by AI may be used in any filing, and a signed certificate must say so. People without a lawyer are covered. AI may be used to find errors, if that is disclosed.',
  'This is one judge’s requirement, not a rule for all of Texas.',
  [('Read the requirement', 'https://www.txnd.uscourts.gov/judge/senior-district-judge-jane-boyle')]),
Q('rule-indiana', '2026-08-01', 'state', 'IN', 'Indiana Supreme Court', 'Trial Rules 11 and 11.1', 'Must check',
  'In Indiana, a signature certifies that cited law is authentic',
  'The change took effect on August 1, 2026.',
  'The signature certifies “that any cited legal authority is authentic.” The rule names filings prepared with the help of AI, and covers people with and without a lawyer.',
  'We found no requirement to disclose AI use.',
  [('Read the order', 'https://www.in.gov/courts/files/order-rules-2026-26S-MS-8.pdf')]),
Q('rule-connecticut', '2026-06-23', 'state', 'CT', 'Connecticut Superior Court', 'Practice Book sections 4-2 and 4-9', 'Must check',
  'Connecticut requires an independent check of what AI produced',
  'The rule took effect on June 23, 2026.',
  'Anyone who uses generative AI for a filed document must independently verify the citations, legal authorities and evidence it produced. Signing certifies that this was done. Failing to do so can cost a party the case.',
  'We found no requirement to disclose AI use.',
  [('Read the rule', 'https://www.jud.ct.gov/legalresources/Docs/LJDocs/Misc/2026/26/pblj_8752.pdf')]),
Q('rule-rhode-island', '2026-06-17', 'state', 'RI', 'Rhode Island Supreme Court', 'Interim guidelines for lawyers', 'Guidance',
  'Rhode Island guides lawyers to verify AI work before filing',
  'The interim guidelines date from June 2026.',
  'Lawyers should review AI output for accuracy, verify citations and statements, and correct errors before filing.',
  'These are guidelines. They deal with telling clients about AI more than telling the court.',
  [('Read the guidelines', 'https://www.courts.ri.gov/attorney-resources/Documents/Interim_Guidelines_Ethical_Use_of_Generative_AI_by_RI_Lawyers.pdf')]),
Q('rule-florida', '2026-06-15', 'state', 'FL', 'Supreme Court of Florida', 'Rule 2.515', 'Must check',
  'Florida replaced local AI disclosure rules with one statewide rule',
  'Local courts in Florida had set different AI disclosure requirements. The state’s highest court replaced them in 2026.',
  'Each signer, lawyer or not, represents that “the legal authorities identified exist and are accurately cited.” The rule’s text does not mention AI. The court’s commentary explains why it was written.',
  'Federal judges in Florida can have their own requirements.',
  [('Read the court’s opinion', 'https://flcourts-media.flcourts.gov/content/download/2489374/opinion/Opinion_SC2026-0673.pdf'), ('Read the Florida Bar News report', 'https://www.floridabar.org/the-florida-bar-news/supreme-court-amends-rules-to-address-ai-use-in-court-filings/')]),
Q('rule-new-york', '2026-06-01', 'state', 'NY', 'New York State Unified Court System', 'Part 161', 'No need to tell',
  'New York State says AI should be allowed, and need not be disclosed',
  'The rule took effect on June 1, 2026, and covers all courts of the state system.',
  'AI use in court papers “should not be prohibited”, and people should not be required to disclose it. A court may adopt a model rule under which a signature certifies that the paper was reviewed.',
  'The rule does not cover federal courts in New York.',
  [('Read the order', 'https://cdn.eriebar.org/2026/03/AO-75-Artifical-Intelligence.pdf')]),
Q('rule-north-dakota', '2026-06-01', 'state', 'ND', 'North Dakota courts', 'Public notice on AI', 'No need to tell',
  'North Dakota does not ask for disclosure just because AI was used',
  'The courts issued a public notice on June 1, 2026.',
  'Disclosure is not required solely because AI was used. Lawyers and people without a lawyer remain responsible for checking facts and citations.',
  'This is a notice, not a new rule. Existing rules or an order in a case may still require disclosure.',
  [('Read the notice', 'https://www.ndcourts.gov/Media/Default/public-notice/Public-Notice-Regarding-Use-of-AI.pdf')]),
Q('rule-oklahoma', '2026-02-18', 'state', 'OK', 'Oklahoma Court of Criminal Appeals', 'Rule 1.17', 'Must check',
  'Oklahoma’s criminal appeals court requires a check of AI text',
  'The rule took effect on February 18, 2026.',
  'A responsible person must verify any part of a document that generative AI produced or changed. Penalties can include striking the document.',
  'The rule covers this one court, not every court in Oklahoma.',
  [('Read the decision adopting it', 'https://okcca.net/cases/2026/OK-CR-7/')]),
Q('rule-vermont', '2025-10-06', 'state', 'VT', 'Vermont Judiciary', 'Administrative Directive 38', 'Must check',
  'Vermont asks everyone who uses AI in court to confirm its accuracy',
  'The directive is dated October 6, 2025.',
  'Court users, including people without a lawyer, must review and confirm AI output that they use in a case, and must protect confidential information.',
  'We found no requirement to disclose AI use.',
  [('Read the directive', 'https://www.vtcourts.gov/AdministrativeDirectiveNo38PolicyonArtificialIntelligence')]),
Q('rule-ohio-federal-judges', '2025-08-27', 'federal', 'OH', 'U.S. District Courts in Ohio', 'Standing orders of four judges', 'AI banned',
  'Four federal judges in Ohio ban AI in filings',
  'Three judges in the Northern District and one in the Southern District have standing orders. The date shown is that of the Southern District order.',
  'The orders ban AI in preparing filings, for lawyers and for people without one. Legal search services are not covered by the ban. Judge Greenberg’s order does cover the AI answers that Google or Bing show. Penalties go up to dismissal of the case.',
  'These are individual judges’ orders, not a rule for all Ohio courts. A lawyer has asked the judges who oversee federal courts in the region to cancel them. We found no decision yet.',
  [('Boyko', 'https://www.ohnd.uscourts.gov/sites/ohnd/files/Boyko.StandingOrder.GenerativeAI.pdf'), ('Fleming', 'https://www.ohnd.uscourts.gov/sites/ohnd/files/Standing%20Order_0.pdf'), ('Greenberg', 'https://www.ohnd.uscourts.gov/sites/ohnd/files/AI%20Ban%20and%20Shadow%20Counsel%20Order.pdf'), ('Newman', 'https://www.ohsd.uscourts.gov/sites/ohsd/files//MJN%20Standing%20Civil%20Order%208.27.25.pdf')]),
Q('rule-illinois', '2024-12-18', 'state', 'IL', 'Supreme Court of Illinois', 'Policy on artificial intelligence', 'AI allowed',
  'Illinois said early that AI use should not be discouraged',
  'The state’s highest court announced its policy on December 18, 2024.',
  'AI use is authorized if it meets legal and ethical standards. Lawyers, judges and people without a lawyer are accountable for their final work.',
  'The policy covers state courts. Federal judges in Illinois set their own requirements.',
  [('Read the announcement', 'https://www.illinoiscourts.gov/News/1485/Illinois-Supreme-Court-Announces-Policy-on-Artificial-Intelligence/news-detail/')]),
Q('rule-new-jersey', '2024-01-24', 'state', 'NJ', 'Supreme Court of New Jersey', 'Preliminary guidelines for lawyers', 'No need to tell',
  'New Jersey’s guidelines do not require lawyers to disclose AI use',
  'The preliminary guidelines are dated January 24, 2024.',
  'The conduct rules “do not require a lawyer to disclose the use of AI”, but a lawyer must check everything AI generates.',
  'These are preliminary guidelines. Federal judges in New Jersey set their own requirements.',
  [('Read the notice', 'https://www.njcourts.gov/sites/default/files/notices/2024/01/n240125a.pdf')]),
]

GEO = json.loads((Path(__file__).parent / 'geo.json').read_text())  # map shapes, made by make_geo.py
CIRC = GEO['circuits']  # federal circuit: its states and territories
CNAME = {'1': 'First', '2': 'Second', '3': 'Third', '4': 'Fourth', '5': 'Fifth', '6': 'Sixth', '7': 'Seventh', '8': 'Eighth', '9': 'Ninth', '10': 'Tenth', '11': 'Eleventh', 'DC': 'D.C.', 'FC': 'Federal', 'US': 'U.S. Supreme Court'}


def A(circ, slug, day, topic, case, result, head, what, decided, open_, ask, cite, src=()):
    """A decision by a federal appeals court. circ is a key of CNAME."""
    CITE[slug] = cite
    e = R(slug, day, 'federal', '', topic, 'U.S. Court of Appeals, ' + CNAME[circ] + ' Circuit', case, result, head, what, decided, open_, ask, list(src))
    return dict(e, circ=circ, states=CIRC.get(circ, []), appeals=True)


CA = 'United States Court of Appeals for the '
REAL = 'Who in your company checks that the cases and facts in an AI draft are real before it goes out?'
ENTRIES += [
A('3', 'third-circuit-ross', '2026-09-29', 'owner', 'Thomson Reuters v. ROSS Intelligence', 'Not fair use',
  'Training a competing AI tool on a rival’s legal summaries was not fair use',
  'ROSS built an AI legal search tool. It was trained on about 25,000 legal memos written by a contractor, who used Westlaw headnotes to frame the questions. Headnotes are short summaries of legal points in a case, written for Westlaw, the Thomson Reuters service that ROSS wanted to compete with.',
  'The appeals court agreed with the trial judge. The 2,243 headnotes at issue were protected by copyright, and using them to train a commercial substitute was not fair use, the rule that allows some copying without permission.',
  'The court said that this tool, unlike generative AI, could not create original text, so the ruling does not settle the question for tools such as ChatGPT. The court refused to rehear the case on December 2, 2026. ROSS may still ask the Supreme Court.',
  'Do you know whose material was used to train the AI you build or buy, and whether you compete with its owner?',
  'Thomson Reuters Enterprise Centre GmbH v. ROSS Intelligence Inc., No. 25-2153, ' + CA + 'Third Circuit, September 29, 2026', [('Read the Akin summary', 'https://www.akingump.com/en/insights/ai-law-and-regulation-tracker/third-circuit-finds-ai-training-use-of-westlaw-headnotes-is-not-fair-use-thomson-reuters-enterprise-centre-gmbh-v-ross-intelligence-inc'), ('Read a news note on the denied rehearing', 'https://www.plagiarismtoday.com/2026/12/03/3-count-no-repeats/')]),
A('2', 'second-circuit-raw-story', '2026-12-04', 'owner', 'Raw Story Media v. OpenAI', 'Case may go on',
  'Two news publishers got a second chance to sue OpenAI over their articles',
  'Two online news publishers say that OpenAI removed copyright details, such as author names, from their articles when it prepared training data. A trial judge had ended the case, finding no concrete harm.',
  'The appeals court sent the case back. The publishers may file an improved complaint, because they now describe how text was copied from their articles. Unauthorized copying is a harm that courts have long recognized.',
  'The court did not decide that OpenAI broke the law. It decided only that the publishers may continue with their new complaint.',
  'Does your company publish material that it would not want copied into AI training data?',
  'Raw Story Media, Inc. v. OpenAI Foundation (In re OpenAI, Inc. Copyright Infringement Litigation), No. 25-1756, ' + CA + 'Second Circuit, December 4, 2026'),
A('9', 'ninth-circuit-github', '2026-09-16', 'owner', 'Doe v. GitHub, Inc.', 'Claim rejected',
  'Programmers lost one claim that Copilot strips credit from their code',
  'Programmers had published code on GitHub. They sued GitHub, Microsoft and OpenAI, saying that the AI assistant Copilot sometimes repeats their code without the author credit and license terms.',
  'The appeals court rejected the claim under the law that forbids removing copyright information. As the programmers themselves described it, Copilot learns from existing code and creates new code. It does not remove credit from a copy.',
  'The court gave no opinion on whether similar code could be ordinary copyright infringement. Claims that license terms were broken were still pending, and the court did not consider how the training data was prepared.',
  'Do your developers check AI-written code for passages that come from someone else’s licensed work?',
  'Doe v. GitHub, Inc., No. 24-7700, 191 F.4th 1061, ' + CA + 'Ninth Circuit, September 16, 2026'),
A('DC', 'dc-circuit-thaler', '2025-03-18', 'owner', 'Thaler v. Perlmutter', 'Registration refused',
  'A machine cannot be the author of a copyrighted work',
  'Stephen Thaler asked the Copyright Office to register a picture. He named his AI system as its only author.',
  'The appeals court upheld the refusal. Copyright law requires a human author. Using AI does not rule out protection, as long as the author is a person.',
  'How much a person must contribute was left for other cases. The Supreme Court declined to hear this one in March 2026.',
  'When your company registers or licenses a work made with AI, who is named as its author?',
  'Thaler v. Perlmutter, No. 23-5233, 130 F.4th 1039, ' + CA + 'District of Columbia Circuit, March 18, 2025; Supreme Court review denied, No. 25-449', [('See the Supreme Court docket', 'https://www.supremecourt.gov/docket/docketfiles/html/public/25-449.html')]),
A('FC', 'federal-circuit-machine-learning', '2025-04-18', 'owner', 'Recentive Analytics v. Fox Corp.', 'Patents invalid',
  'Using ordinary machine learning in a new field is not enough for a patent',
  'Recentive owned four patents on using machine learning to plan live events and television schedules. It sued Fox, saying that Fox infringed all four.',
  'The appeals court agreed that the patents were invalid. A patent that only applies generic machine learning to a new kind of data, without improving the machine learning itself, is not allowed.',
  'The court said that machine learning may still lead to inventions that can be patented. The Supreme Court declined to hear the case in December 2025.',
  'If you plan to patent an AI method, can you show what you improved in the technology itself?',
  'Recentive Analytics, Inc. v. Fox Corp., No. 2023-2437, 134 F.4th 1205, ' + CA + 'Federal Circuit, April 18, 2025; Supreme Court review denied, No. 25-505', [('See the Supreme Court docket', 'https://www.supremecourt.gov/docket/docketfiles/html/public/25-505.html')]),
A('FC', 'federal-circuit-ai-inventor', '2022-08-05', 'owner', 'Thaler v. Vidal', 'AI cannot be inventor',
  'An AI system cannot be named as the inventor on a patent',
  'Stephen Thaler filed two patent applications that named his AI system as the only inventor. The Patent Office rejected them.',
  'The appeals court agreed with the Patent Office. Under the Patent Act, an inventor must be a human being.',
  'The court did not decide whether a person who invents with the help of AI can get a patent.',
  'When AI helps your engineers, do you record what each person contributed?',
  'Thaler v. Vidal, No. 2021-2347, 43 F.4th 1207, ' + CA + 'Federal Circuit, August 5, 2022'),
A('5', 'fifth-circuit-judge-ai-errors', '2026-10-22', 'filing', 'Jackson Federation of Teachers v. Fitch', 'New judge ordered',
  'An appeals court took a case away from a judge after AI errors in his order',
  'A trial judge blocked a Mississippi state law. His first order named people who were not in the case and quoted words that the law does not contain. He later said that a law clerk had used AI on a draft. The corrected order still cited a case that does not exist.',
  'The appeals court canceled the judge’s later order, which had kept the law blocked, and sent the case to a different judge. It criticized both the invented facts and the legal reasoning.',
  'The court did not finally decide whether the state law is valid. That is for the new judge.',
  'If a decision in your company rests on an AI summary, could you trace each fact back to its source?',
  'Jackson Federation of Teachers v. Fitch, No. 25-60496, ' + CA + 'Fifth Circuit, October 22, 2026'),
A('5', 'fifth-circuit-fletcher', '2026-02-18', 'filing', 'Fletcher v. Experian Information Solutions', 'Lawyer fined $2,500',
  'A lawyer who was not open about using AI was fined $2,500',
  'A lawyer’s brief contained invented quotations and wrong statements. When the court first asked, she did not mention AI. She admitted using it only when asked directly.',
  'The court fined her $2,500 and said that a more open answer would probably have led to a smaller penalty. AI can help if it is used carefully, but a lawyer must check what it produces.',
  'The court explained that it had considered a special rule on AI and decided that the existing rules were enough.',
  'If a customer or a court asked whether AI was used, would your people give a clear answer the first time?',
  'Fletcher v. Experian Information Solutions, Inc., No. 25-20086, 168 F.4th 231, ' + CA + 'Fifth Circuit, February 18, 2026'),
A('9', 'ninth-circuit-suspension', '2026-06-03', 'filing', 'Lnu v. Blanche', 'Lawyers suspended',
  'Two lawyers were suspended for six months over invented cases and false explanations',
  'Two lawyers filed briefs with cases that do not exist. They called the errors typing mistakes and repeatedly denied that AI could be the cause. They later accepted that staff had probably used it.',
  'The court fined each of them $2,500 and suspended both from practice before it for six months. For two years, their firm must state in each filing there whether AI was used and name the tool. Leaving the checking to staff was no excuse.',
  'The court said that it was not punishing the use of AI itself. What counts is that the person who signs has read the sources.',
  'When staff or contractors use AI on work that you sign, do they have to tell you?',
  'Lnu v. Blanche, No. 24-4790, 177 F.4th 1014, ' + CA + 'Ninth Circuit, June 3, 2026'),
A('6', 'sixth-circuit-whiting', '2026-03-13', 'filing', 'Whiting v. City of Athens, Tennessee', 'Lawyers fined $15,000 each',
  'Two lawyers were fined $15,000 each after refusing to explain false citations',
  'The court found more than two dozen false citations and misstatements of fact in briefs by two lawyers. It asked who wrote them, whether AI was used and how they were checked. The lawyers did not answer, and attacked the order instead.',
  'Each lawyer must pay $15,000. Together they must also pay the other side’s legal fees for the appeals and double its costs.',
  'The court did not find that AI was used, because the lawyers never answered.',
  'Could you show how a document was written and checked if someone asked?',
  'Whiting v. City of Athens, Tennessee, Nos. 24-5918, 24-5919 and 25-5424, 170 F.4th 455, ' + CA + 'Sixth Circuit, March 13, 2026'),
A('7', 'seventh-circuit-perez-castillo', '2026-06-01', 'filing', 'Perez-Castillo v. Blanche', 'Lawyer fined $5,000',
  'A lawyer was fined $5,000 for signing an AI-damaged brief that he had not reviewed',
  'A lawyer hired another lawyer to write a brief. It contained two dozen false or untraceable quotations. The writer said that ChatGPT had been used only to polish the text and had added the errors. The lawyer who hired the writer signed the brief without reviewing it. After the court warned him, he filed a second version, again without review.',
  'The court fined the lawyer who signed $5,000, and reported the matter to the state body that disciplines lawyers. The court did not penalize the writer for now.',
  'The court said that not every misuse of AI deserves a penalty. In earlier, less serious cases it had given only a warning or no penalty.',
  'Do you check outside contractors’ work for AI errors before you put your name on it?',
  'Perez-Castillo v. Blanche, No. 25-1988, 177 F.4th 837, ' + CA + 'Seventh Circuit, June 1, 2026'),
A('3', 'third-circuit-mccarthy', '2026-03-27', 'filing', 'McCarthy v. Drug Enforcement Administration', 'Lawyer reprimanded',
  'AI summaries from a non-lawyer went into a brief unchecked, and the lawyer was reprimanded',
  'A lawyer received AI-made summaries of eight earlier decisions from someone who is not a lawyer. He put them into his brief without checking. Seven were wrong, and one decision did not exist.',
  'The court reprimanded him for lack of care. It was lenient partly because this was its first chance to speak about AI. It said that later violators may face any available penalty.',
  'The court said that AI can be helpful with proper supervision. One judge wanted a harsher penalty.',
  'Do you tell your lawyer when something you send was written by AI?',
  'Stephen McCarthy, P.A. v. Drug Enforcement Administration, No. 24-2704, 171 F.4th 245, ' + CA + 'Third Circuit, March 27, 2026'),
A('11', 'eleventh-circuit-akerlund', '2026-07-10', 'filing', 'Akerlund v. Atlas Air, Inc.', 'Referred for discipline',
  'A lawyer withdrew eight invented cases, and those were not even the right ones',
  'A lawyer’s brief relied on at least eight cases that do not exist. When the other side noticed, he withdrew eight cases. They were different ones, and they did not exist either.',
  'The court said that handing legal work over to AI completely “is not competent”. It sent the matter to its committee on lawyer conduct.',
  'This opinion does not set a penalty. His clients also lost the appeal, for other legal reasons.',
  REAL,
  'Akerlund v. Atlas Air, Inc., No. 24-11033, 181 F.4th 1200, ' + CA + 'Eleventh Circuit, July 10, 2026'),
A('10', 'tenth-circuit-lichfield', '2026-07-27', 'filing', 'Lichfield v. Kubler', 'Warning, no penalty',
  'Few errors, corrected late: a lawyer got a warning instead of a penalty',
  'A brief cited one source that does not exist and misdescribed two real cases. The lawyer filed a proper correction only after judges asked about it at the hearing.',
  'The court gave no penalty, because the errors were fewer than in an earlier case. It said that such errors should be corrected openly and without being asked.',
  'The court assumed that AI caused the errors. It did not establish it.',
  'If you find an AI error in something already sent, who decides how to correct it?',
  'Lichfield v. Kubler, No. 25-4135, 183 F.4th 1248, ' + CA + 'Tenth Circuit, July 27, 2026'),
A('1', 'first-circuit-molina-diaz', '2026-11-24', 'filing', 'Molina-Diaz v. Blanche', 'Training ordered',
  'A lawyer who admitted AI errors was sent to training',
  'A brief cited cases that appeared not to exist. The lawyer accepted responsibility and said that she had not checked what AI research had given her.',
  'The court ordered her to take courses on citations, honesty toward the court and the responsible use of AI, and to prove it within 90 days.',
  'This is a short order about one lawyer. It does not forbid the use of AI.',
  'Have the people who use AI in your company been trained to check it?',
  'Molina-Diaz v. Blanche, No. 25-2091, ' + CA + 'First Circuit, order of November 24, 2026'),
A('4', 'fourth-circuit-nwaubani', '2026-03-11', 'filing', 'In re Nwaubani', 'Public warning',
  'Invented cases break the rules whether or not AI wrote them',
  'A lawyer cited three cases that do not exist, and said that he had meant to cite others.',
  'The court gave him a public warning. It did not need to find out whether AI was used, because filing a brief with invented cases is wrong “no matter how it is done”.',
  'The opinion is unpublished, which means that it does not bind other courts in the circuit.',
  REAL,
  'In re Nwaubani, No. 25-9517, 2026 WL 687194, ' + CA + 'Fourth Circuit, March 11, 2026 (unpublished)'),
A('8', 'eighth-circuit-american-tripoli', '2026-08-07', 'filing', 'MOSenecaManufacturer, LLC v. Federal Mine Safety and Health Review Commission', 'Appeal dismissed',
  'A company cited cases that nobody could find, and its case was thrown out',
  'A mining company, called American Tripoli in the opinion, cited two cases in a dispute before a federal safety agency. The agency could not find them and asked for copies. The company did not provide them.',
  'The agency concluded that the cases were fabricated and closed the matter. The appeals court then dismissed the company’s appeal because its request did not name the decision it wanted reviewed.',
  'Nobody established that AI was used. At the hearing, the company’s lawyer only guessed that the cases were “AI hallucinations”.',
  REAL,
  'MOSenecaManufacturer, LLC v. Federal Mine Safety and Health Review Commission, No. 25-1349, 186 F.4th 515, ' + CA + 'Eighth Circuit, August 7, 2026'),
]
for e in ENTRIES:
    if e['slug'] == 'rule-tenth-circuit':
        e['appeals'] = True
def H(slug, day, st, ct, court, topic, case, result, head, what, decided, binds, open_, ask, cite, src, weight='binds'):
    """A decision by the U.S. Supreme Court (ct='us'), a state's highest court ('high') or a state appeals court ('sapp')."""
    CITE[slug] = cite
    e = R(slug, day, 'federal' if ct == 'us' else 'state', st, topic, court, case, result, head, what, decided, open_, ask, src)
    return dict(e, ct=ct, binds=binds, weight=weight, **({'circ': 'US'} if ct == 'us' else {}))


CHECK = 'If a lawyer files a paper for your company, who has opened and read every case it cites?'
ENTRIES += [
H('supreme-court-cox', '2026-03-25', '', 'us', 'Supreme Court of the United States', 'owner', 'Cox Communications v. Sony Music', 'Provider not liable',
  'Knowing that users copy music does not make an internet provider liable',
  'Record companies sued Cox, an internet provider. They said that Cox kept serving customers it knew were copying music illegally.',
  'The Supreme Court sided with Cox. A company that provides a service answers for its users’ copying only if it intended the service to be used that way. That means it encouraged the copying, or offered a service tailored to it. Knowing about the copying is not enough.',
  'Every court in the country, federal and state. This is the highest court, and copyright is federal law.',
  'The case was not about AI, and the opinion does not mention it. Lawyers expect it to help AI companies when users make infringing copies with their tools. It does not decide whether training AI on protected work is allowed.',
  'Does your marketing ever suggest using your product to copy someone else’s work?',
  'Cox Communications, Inc. v. Sony Music Entertainment, No. 24-171, 607 U.S. 583, Supreme Court of the United States, March 25, 2026', [('Read the opinion', 'https://www.supremecourt.gov/opinions/25pdf/24-171_diff_086c.pdf'), ('Read what it may mean for AI companies', 'https://www.arnoldporter.com/en/perspectives/advisories/2026/04/supreme-court-narrows-secondary-copyright-liability-in-cox')]),
H('supreme-court-chatrie', '2026-06-29', '', 'us', 'Supreme Court of the United States', 'evidence', 'Chatrie v. United States', 'It was a search',
  'Your phone’s location history stays private even when Google holds it',
  'Police investigating a crime got phone location records from Google for everyone near the scene. One of those people, Chatrie, argued that this was a search under the Constitution.',
  'The Supreme Court agreed. People can reasonably expect their phone’s location records to stay private, even for a short period and even when a technology company stores them. Collecting those records was a search.',
  'Every court in the country, federal and state. This is the highest court, and the question was about the U.S. Constitution.',
  'The opinion covers phone location records. It does not mention AI or AI chats, and it sets no rule for everything a technology company stores. We list it because AI chats are also stored by technology companies, and a court may be asked to compare the two. Whether the warrant in this case was good enough was sent back to a lower court.',
  'Do you know which technology companies hold records about your people, and for how long?',
  'Chatrie v. United States, No. 25-112, 609 U.S. 605, Supreme Court of the United States, June 29, 2026', []),
H('new-jersey-facial-recognition', '2026-06-24', 'NJ', 'high', 'Supreme Court of New Jersey', 'evidence', 'State v. Miles', 'Must be disclosed',
  'Prosecutors must tell the defense which face-matching tool police used, and how',
  'Police investigating a fatal shooting ran an Instagram photo through a facial recognition system. It returned Tybear Miles and several other possible matches. Miles was charged with murder and asked for details about the system.',
  'All the justices agreed that prosecutors must identify the tool and explain how it was used. That includes its name, maker, version, published error rates, the photo that was searched and the other matches. Without this, Miles could not properly defend himself.',
  'All state courts in New Jersey. The court said that this basic information will be the minimum in most cases. Courts elsewhere may follow it, but do not have to.',
  'The tool’s secret source code does not have to be handed over for now. Miles may ask again if he shows a particular need for it.',
  'If a decision at your company rests on an AI match or score, could you say which tool and version made it?',
  'State v. Miles, No. A-41-24 (090275), 264 N.J. 209, Supreme Court of New Jersey, June 24, 2026', [('See the court’s case page', 'https://www.njcourts.gov/cases/a-41-24')]),
H('colorado-ai-images', '2025-10-13', 'CO', 'high', 'Supreme Court of Colorado', 'evidence', 'In re People in Interest of S.G.H.', 'Charges dismissed',
  'An older law did not cover fake nude images made with AI',
  'A 14-year-old was accused of using AI to turn ordinary photos of three classmates into fake nude images. Prosecutors used a child exploitation law written before such tools were common.',
  'The Colorado Supreme Court ordered the charges dismissed. In December 2023, when the images were allegedly made, the law covered copies of real images, not images made by AI.',
  'All state courts in Colorado, for conduct before the law changed.',
  'Colorado changed its law in 2025, and it now covers realistic images made by computer. The court said that it does not condone what the student was accused of.',
  'Do your conduct policies cover AI-made images of real people, or only real photos?',
  'In re People in Interest of S.G.H., No. 25SA29, 2025 CO 59, 578 P.3d 505, Supreme Court of Colorado, October 13, 2025', [('Read the opinion', 'https://www.coloradojudicial.gov/system/files/opinions-2025-10/25SA29.pdf')]),
H('georgia-prosecutor-ai', '2026-05-05', 'GA', 'high', 'Supreme Court of Georgia', 'filing', 'Payne v. State', 'Order thrown out',
  'A prosecutor’s AI mistakes ended up in a judge’s own order',
  'Hannah Payne was asking for a new trial in a murder case. A prosecutor used AI to draft the state’s papers and the order that the judge then signed. Nobody checked the AI’s citations, and the signed order contained cases that do not exist or do not say what was claimed.',
  'The Georgia Supreme Court threw out the order and told the trial court to write a new one, without help from either side. It barred the prosecutor from practicing before it for six months and required extra training.',
  'All state courts in Georgia. The court also urged trial judges to check draft orders with AI in mind.',
  'The court said that it has no rule against responsible use of AI. Two justices disagreed with criticizing the elected district attorney as well. The decision does not say whether Payne gets a new trial.',
  'When someone hands you a finished draft to sign, do you ask whether AI wrote it?',
  'Payne v. State, No. S26A0459, Supreme Court of Georgia, May 5, 2026', [('Read the ABA Journal report', 'https://www.abajournal.com/news/article/georgia-prosecutor-suspended-for-ai-use-by-state-supreme-court')]),
H('alabama-appeal-dismissed', '2026-04-24', 'AL', 'high', 'Supreme Court of Alabama', 'filing', 'Ibach v. Stewart', 'Appeal dismissed',
  'Two clients lost their appeal because of their lawyer’s fake AI cases',
  'A lawyer filed a brief with invented cases. When the other side pointed this out, the lawyer apologized in the next brief, and then cited more cases that do not exist.',
  'The Alabama Supreme Court dismissed the clients’ appeal. The lawyer must pay $17,200 to the other side and double court costs, needs another lawyer’s signature to file there again, and was reported to the state bar.',
  'All state courts in Alabama. The court said that penalties still depend on the facts of each case.',
  'The court called these facts especially serious, so dismissal is not automatic. It also said that AI research can be helpful when the results are checked.',
  CHECK,
  'Ibach v. Stewart, No. SC-2025-0106, Supreme Court of Alabama, April 24, 2026', [('Read the Bloomberg Law report', 'https://news.bloomberglaw.com/litigation/alabama-justices-toss-case-over-egregious-attorney-ai-misuse')]),
H('nebraska-no-lawyer-ai', '2026-10-02', 'NE', 'high', 'Supreme Court of Nebraska', 'filing', 'Shannon v. Shannon', 'Brief struck',
  'People without a lawyer also answer for the fake cases their AI invents',
  'A man without a lawyer used AI to write his appeal. His brief cited cases that do not exist and got the law wrong.',
  'The Nebraska Supreme Court struck his brief, which means that it was not considered. The court looked for obvious errors by itself, found none and left the decision against him in place.',
  'All state courts in Nebraska. The court said that the duty is the same with or without a lawyer.',
  'The court stopped short of dismissing the appeal because the question was new. It warned that next time it may. In Prososki v. Regan, in March 2026, it had dismissed an appeal over a lawyer’s invented citations.',
  'If your company handles a small dispute without a lawyer, who checks what the AI wrote?',
  'Shannon v. Shannon, No. S-25-546, 322 Neb. 451, Supreme Court of Nebraska, October 2, 2026; see also Prososki v. Regan, No. S-25-295, 321 Neb. 38, 32 N.W.3d 593, Supreme Court of Nebraska, March 20, 2026', []),
H('connecticut-chatgpt-editing', '2026-07-31', 'CT', 'high', 'Supreme Court of Connecticut', 'filing', 'TOV Realty v. Suarez', 'Lawyer penalized',
  'ChatGPT was asked to polish a brief, and it changed the citations',
  'A lawyer did the research properly and checked every citation. He then pasted the draft into ChatGPT to improve the writing. Without his noticing, it added new citations and altered others.',
  'The Connecticut Supreme Court found that he broke the duty of competence, because nobody checked the text again. He must take six hours of training, and he and his firm must each donate $1,000 to legal education.',
  'All state courts in Connecticut, as guidance on what lawyers must do. The penalty itself concerns one lawyer and his firm.',
  'The court said that this was carelessness, not an attempt to deceive, and that it does not reject new technology.',
  'After AI edits a document, does someone compare it with the version that was already checked?',
  'TOV Realty, LLC v. Suarez, Nos. SC 21183 and SC 21184, 355 Conn. 902, 360 A.3d 1062, Supreme Court of Connecticut, July 31, 2026', [('Read the order', 'https://jud.ct.gov/LegalResources/Docs/LJDocs/CTReports/2026/32/ord355_8806.pdf')]),
H('dc-court-of-appeals-brief', '2026-09-03', 'DC', 'high', 'District of Columbia Court of Appeals', 'filing', 'Douglas v. Deutsche Bank', 'Brief struck',
  'A bank’s brief was thrown out because four of its cases did not exist',
  'A lawyer for Deutsche Bank used Google’s AI search to find cases and did not check them. The court could not find four of them.',
  'The court struck the bank’s brief and refused to accept a version with the false cases removed. It sent the matter to the office that disciplines lawyers.',
  'The local courts of Washington, D.C. This court is the highest local court there, like a state supreme court. It is not the D.C. Circuit, which is a federal court.',
  'The court did not decide whether any lawyer broke the conduct rules. It said that lawyers who refuse even to understand AI do so at their own peril.',
  CHECK,
  'Douglas v. Deutsche Bank National Trust Company, No. 24-CV-1099, 363 A.3d 1088, District of Columbia Court of Appeals, September 3, 2026', [('Read the ABA Journal report', 'https://www.abajournal.com/news/article/dc-circuit-blames-deutsche-bank-lawyers-for-ai-hallucinations')]),
H('new-mexico-fake-witnesses', '2026-09-09', 'NM', 'high', 'Supreme Court of New Mexico', 'filing', 'State v. Sandoval', 'Lawyer in contempt',
  'ChatGPT invented witnesses in a murder appeal',
  'A defense lawyer used ChatGPT to write an appeal brief in a murder case and did not check it. The brief quoted testimony from four people who were never witnesses, two of them described as police officers.',
  'The New Mexico Supreme Court held the lawyer in contempt and ordered a payment of $5,000. The lawyer may not appear there while the disciplinary board looks into it. The client gets a new lawyer and new briefs.',
  'Only the people in this case. The court chose not to publish the decision as a precedent, so it is notable but does not set a rule.',
  'The appeal itself has not been decided.',
  'AI can invent facts as well as cases. Who checks the facts in your AI drafts against the record?',
  'State v. Sandoval, No. S-1-SC-40845, Supreme Court of New Mexico, September 9, 2026 (not published as a precedent)', [('Read a news report', 'https://www.thestar.com.my/tech/tech-news/2026/09/11/chatgpt-invented-fake-police-testimony-in-murder-appeal-new-mexico-high-court-says-')], 'notable'),
H('arizona-ai-victim-video', '2026-09-30', 'AZ', 'sapp', 'Arizona Court of Appeals, Division One', 'evidence', 'State v. Horcasitas', 'Sentence thrown out',
  'An AI video of a dead man speaking to the judge cost the state its sentence',
  'Gabriel Horcasitas was convicted of killing Christopher Pelkey. At sentencing, the family played an AI video in which a recreated Pelkey spoke to the court in his own voice and offered forgiveness. The judge said that he loved it.',
  'The appeals court kept the conviction but threw out the sentence. The video presented the family’s imagined words as the victim’s own, and no disclaimer could fix that. Real video of the victim was allowed.',
  'Trial courts in Arizona, for now. The state has asked the Arizona Supreme Court to take the case, No. CR-26-0309-PR. We found no answer as of December 14, 2026.',
  'The ruling is about one sentencing. It does not ban every use of AI video in court.',
  'If you use AI to recreate a real person’s face or voice, would viewers take the words as theirs?',
  'State v. Horcasitas, No. 1 CA-CR 25-0191, Arizona Court of Appeals, Division One, September 30, 2026; petition for review filed November 30, 2026, Arizona Supreme Court No. CR-26-0309-PR', [('Read the opinion', 'https://coa1.azcourts.gov/Portals/1/OpinionFiles/Div1/2026/State%20v.%20Horcasitas%20-%201%20CA-CR%2025-0191%20-%20Opinion.pdf'), ('Read about the petition', 'https://facesinthefootnotes.com/2026/12/04/christopher-pelkey-ai-video-arizona-supreme-court-november-2026-filings/')]),
H('california-noland', '2025-09-12', 'CA', 'sapp', 'California Court of Appeal, Second District', 'filing', 'Noland v. Land of the Free', '$10,000 penalty',
  'California’s first published warning about fake AI quotes cost a lawyer $10,000',
  'A lawyer used AI tools to improve an appeal brief. Of the 23 quotes from court cases in the opening brief, 21 were invented.',
  'The appeals court ordered the lawyer to pay $10,000. It said that no paper should be filed in any court unless the responsible lawyer has personally read and checked every citation in it.',
  'All trial courts in California, because the opinion is published.',
  'The other side got no money. It had not told the court about the fake quotes and seems to have learned of them only from the court.',
  'Would your lawyers notice invented quotes in the other side’s papers?',
  'Noland v. Land of the Free, L.P., No. B331918, 114 Cal. App. 5th 426, 430–31, 445–48, California Court of Appeal, Second District, Division Three, September 12, 2025', [('Read the McGuireWoods summary', 'https://mcguirewoods.com/client-resources/alerts/2025/9/california-appellate-court-issues-10k-sanctions-in-states-first-published-opinion-on-ai-hallucinated-case-citations')]),
H('california-fake-cases-in-order', '2026-03-05', 'CA', 'sapp', 'California Court of Appeal, Fourth District', 'filing', 'In re Domestic Partnership of Campos and Munoz', 'Error, but order stands',
  'A court may not rest its decision on cases that do not exist',
  'In a dispute over a dog, a family court signed an order that relied on two invented cases. The lawyer for one side had prepared the order. The other side had used the false cases first.',
  'The appeals court said that relying on invented cases is an error by the court. The order still stood, because the side that complained had submitted it without checking. The other side’s lawyer must pay $5,000.',
  'All trial courts in California, because the opinion is published.',
  'The court did not say how judges should decide who keeps a pet. The record was not complete enough.',
  'If the other side cites something you cannot find, do you say so at once?',
  'In re Domestic Partnership of Campos and Munoz, No. D085584, 118 Cal. App. 5th 1112, California Court of Appeal, Fourth District, Division One, March 5, 2026, as modified March 13, 2026', [('Read the ABA Journal report', 'https://www.abajournal.com/news/article/california-appeals-court-upholds-trial-order-citing-hallucinated-cases')]),
H('new-york-letennier', '2026-01-08', 'NY', 'sapp', 'New York Appellate Division, Third Department', 'filing', 'Deutsche Bank v. LeTennier', '$10,000 in penalties',
  'In New York, both the lawyer and the client paid after 23 fake cases',
  'A homeowner was fighting a foreclosure. His lawyer’s five appeal papers cited at least 23 invented cases. The lawyer told the court that about 90 percent of the citations were accurate.',
  'The court said that this was unacceptable even if true. The lawyer must pay $7,500: $5,000 for the invented cases and $2,500 for a baseless appeal. The client must pay $2,500 for pursuing that appeal.',
  'Trial courts in this court’s part of New York State, and usually trial courts elsewhere in the state unless their own appeals court has said otherwise.',
  'The court said that AI may be used to prepare court papers, as long as a person checks every fact and citation. It called this the first appeals decision in New York on penalties for misusing AI.',
  CHECK,
  'Deutsche Bank National Trust Company v. LeTennier, No. CV-23-0713, 2026 NY Slip Op 00040, 251 A.D.3d 97, New York Supreme Court, Appellate Division, Third Department, January 8, 2026', [('Read the opinion', 'https://www.nycourts.gov/reporter/3dseries/2026/2026_00040.htm')]),
]
CITE.update({
    'california-anthropic-books': 'Bartz v. Anthropic PBC, Case No. 3:24-cv-05417-WHA, 787 F. Supp. 3d 1007, United States District Court for the Northern District of California, June 23, 2025',
    'california-meta-books': 'Kadrey v. Meta Platforms, Inc., Case No. 3:23-cv-03417-VC, 788 F. Supp. 3d 1026, United States District Court for the Northern District of California, June 25, 2025',
    'california-image-generators': 'Andersen v. Stability AI Ltd., Case No. 3:23-cv-00201-WHO, 744 F. Supp. 3d 956, United States District Court for the Northern District of California, August 12, 2024',
    'california-workday-hiring': 'Mobley v. Workday, Inc., Case No. 3:23-cv-00770-RFL, 740 F. Supp. 3d 796, United States District Court for the Northern District of California, July 12, 2024',
    'california-otter-notetaker': 'In re Otter.AI Privacy Litigation, Case No. 5:25-cv-06911-EKL, United States District Court for the Northern District of California, August 13, 2026',
    'california-google-call-center': 'Ambriz v. Google, LLC, Case No. 3:23-cv-05437-RFL, 2025 WL 830450, United States District Court for the Northern District of California, February 10, 2025',
    'california-cigna-algorithm': 'Kisting-Leung v. Cigna Corp., Case No. 2:23-cv-01477-DAD, 780 F. Supp. 3d 985, United States District Court for the Eastern District of California, March 31, 2025',
    'new-york-chatgpt-logs': 'In re OpenAI, Inc., Copyright Infringement Litigation, Case No. 1:23-cv-08292-SHS, United States District Court for the Southern District of New York, January 5, 2026',
    'new-york-cloned-voices': 'Lehrman v. Lovo, Inc., Case No. 1:24-cv-03770-JPO, 790 F. Supp. 3d 348, United States District Court for the Southern District of New York, July 10, 2025',
    'new-york-cohere-summaries': 'Advance Local Media LLC v. Cohere Inc., Case No. 1:25-cv-01305-CM, United States District Court for the Southern District of New York, November 13, 2025',
    'new-york-telus-ai-claims': 'Sarria v. TELUS International (CDA) Inc., Case No. 1:25-cv-00889-VM, United States District Court for the Southern District of New York, August 11, 2026',
    'new-york-cvs-ai-denials': 'Louisiana Sheriffs’ Pension and Relief Fund v. CVS Health Corp., Case No. 1:24-cv-05303-MMG, United States District Court for the Southern District of New York, August 27, 2026',
    'texas-epic-ai-limits': 'Fischman v. Epic Systems Corp., Case No. 3:26-cv-00770-D, United States District Court for the Northern District of Texas, October 23, 2026',
    'mississippi-invented-testimony': 'Pauliah v. University of Mississippi Medical Center, Case No. 3:23-cv-03113-CWR-ASH, United States District Court for the Southern District of Mississippi, December 30, 2025',
    'texas-goodyear-brief': 'Gauthier v. Goodyear Tire &amp; Rubber Co., Case No. 1:23-cv-00281-MAC, United States District Court for the Eastern District of Texas, November 25, 2024',
})
# batch 1, January 2, 2027: 2nd, 5th and 9th Circuits and their states
ENTRIES += [
R('california-anthropic-books', '2025-06-23', 'federal', 'CA', 'owner', 'U.S. District Court, Northern District of California', 'Bartz v. Anthropic PBC', 'Training allowed, piracy not',
  'Training AI on books was fair use, but keeping a pirated library was not',
  'Authors sued Anthropic, the maker of Claude. The company had bought and scanned some books, downloaded millions of others from pirate sites, and used books from its library to train its AI.',
  'The judge said that training on the books was fair use, and so was scanning books that the company had bought. Keeping pirated copies in a permanent library was not.',
  'The appeals court never ruled on this. The company agreed to pay $1.5 billion to settle claims over the pirated books, and a judge gave final approval in July 2026.',
  'If you train or adjust an AI model, can you show where every document came from?',
  [('Read a law firm’s summary of the settlement', 'https://www.polsinelli.com/publications/ai-vs-authors-update-court-approves-historic-anthropic-settlement-while-meta-litigation-continues')]),
R('california-meta-books', '2025-06-25', 'federal', 'CA', 'owner', 'U.S. District Court, Northern District of California', 'Kadrey v. Meta Platforms', 'Meta won, narrowly',
  'Meta won over training on books because the authors brought too little evidence',
  'Thirteen authors sued Meta for downloading their books from pirate sites and using them to train its AI, Llama.',
  'The judge ruled for Meta on training. He said the authors might have won by showing that AI-made books would flood the market for theirs, but they offered no real evidence of it.',
  'The decision covers only these authors and does not say that training on protected books is generally lawful. A claim that Meta shared the books while downloading them was still being fought in 2026.',
  'Would you know if an AI product was taking customers from your own published work?',
  []),
R('california-image-generators', '2024-08-12', 'federal', 'CA', 'owner', 'U.S. District Court, Northern District of California', 'Andersen v. Stability AI', 'Main claims go forward',
  'Artists may continue their copyright case against AI image makers',
  'Ten artists said that companies behind AI image generators, including Stability AI and Midjourney, trained them on their pictures without permission.',
  'The judge let the copyright claims against all four companies go forward. He dismissed the claims about removed copyright information.',
  'This was an early ruling on whether the complaint was good enough. Whether the training was fair use had not been decided.',
  'Do you know which AI image tools your marketing team uses, and what their makers promise if an artist sues?',
  []),
R('california-workday-hiring', '2024-07-12', 'federal', 'CA', 'decide', 'U.S. District Court, Northern District of California', 'Mobley v. Workday, Inc.', 'Case goes forward',
  'The company that sells AI hiring software can be sued for discrimination',
  'Derek Mobley said that Workday’s screening software rejected him and others because of race, age and disability. Workday said that it is not the employer.',
  'The judge said that the case may go forward. If employers hand the job of rejecting applicants to software, its maker can be treated as their agent under discrimination law.',
  'No court has decided whether the software discriminated. In 2025 the judge allowed a group case for older applicants to begin. Workday has asked to end that group case, with a hearing set for March 9, 2027.',
  'If software screens your job applicants, who checks whom it rejects, and why?',
  []),
R('california-otter-notetaker', '2026-08-13', 'federal', 'CA', 'listen', 'U.S. District Court, Northern District of California', 'In re Otter.AI Privacy Litigation', 'Main claims go forward',
  'An AI notetaker must face claims that it recorded meetings without consent',
  'People who were in online meetings said that Otter’s AI notetaker recorded and transcribed them without everyone’s consent, and that Otter used the recordings to train its AI.',
  'The judge let the main wiretapping and voiceprint claims go forward. She dismissed others, including the computer hacking claims.',
  'This is an early ruling. Nobody has yet proved what the notetaker did or whether people agreed to it.',
  'Before an AI notetaker joins a meeting, does everyone in the meeting agree?',
  []),
R('california-google-call-center', '2025-02-10', 'federal', 'CA', 'listen', 'U.S. District Court, Northern District of California', 'Ambriz v. Google, LLC', 'Case goes forward',
  'Google’s AI that listens to customer calls may count as an eavesdropper',
  'People called the customer service lines of several companies. They said that Google’s AI transcribed and analyzed the calls without telling them.',
  'The judge let the case go forward under California’s wiretapping law. It was enough, at this stage, that Google was able to use the calls for its own purposes, even if it never did.',
  'Judges disagree about this test, and no one has proved that Google used the calls.',
  'If AI listens to your customer calls, are callers told, and what may the AI company do with the recordings?',
  []),
R('california-cigna-algorithm', '2025-03-31', 'federal', 'CA', 'decide', 'U.S. District Court, Eastern District of California', 'Kisting-Leung v. Cigna Corp.', 'Partly goes forward',
  'Patients may challenge a health insurer that denied claims by algorithm',
  'Patients said that Cigna used an algorithm to deny claims in large batches, and that its doctors spent an average of 1.2 seconds on each one without opening the file.',
  'The judge let some patients go forward with claims that Cigna broke its duties to them and California’s unfair competition law. He dismissed the direct claims for benefits, with a chance to try again.',
  'These are the patients’ allegations. The court has not decided whether the system worked as they describe.',
  'When software recommends a “no,” does a person really look at the case before the customer hears it?',
  []),
R('new-york-chatgpt-logs', '2026-01-05', 'federal', 'NY', 'chats', 'U.S. District Court, Southern District of New York', 'In re OpenAI Copyright Infringement Litigation', '20 million chats handed over',
  'OpenAI must hand over 20 million ChatGPT conversations, with names removed',
  'News publishers suing OpenAI asked for a sample of 20 million ChatGPT conversations. OpenAI wanted to hand over only those that touched on the publishers’ articles.',
  'The judge ordered the full sample. He said that users’ privacy was protected well enough, because the sample was limited, identifying details were removed and a court order restricts who may see it.',
  'This is about evidence only. It does not decide whether OpenAI broke copyright law.',
  'Would your people type the same things into a chatbot if they knew that a court could order the chats handed over?',
  []),
R('new-york-cloned-voices', '2025-07-10', 'federal', 'NY', 'owner', 'U.S. District Court, Southern District of New York', 'Lehrman v. Lovo, Inc.', 'Partly goes forward',
  'Voice actors may sue over AI copies of their voices, but mostly not under copyright',
  'Two voice actors were hired online for recordings that they were told were for research only. They say that Lovo turned the recordings into AI voices and sold them.',
  'The judge let claims go forward for broken promises, for misuse of their voices under New York law and for misleading customers. Most of the copyright claims were dismissed, because copyright does not protect a voice in itself.',
  'This is an early ruling. The judge gave the actors a chance to explain better how their recordings were used for training.',
  'If you use an AI voice, can the seller show that the real person agreed?',
  []),
R('new-york-cohere-summaries', '2025-11-13', 'federal', 'NY', 'owner', 'U.S. District Court, Southern District of New York', 'Advance Local Media v. Cohere', 'Case goes forward',
  'AI summaries of news articles may break copyright law',
  'News publishers sued the AI company Cohere. They said that its AI copied their articles, gave readers summaries that replace them, and put publishers’ names on articles that it made up.',
  'The judge refused to dismiss the disputed claims, including those about summaries and about publishers’ names on invented articles.',
  'The judge decided only that the publishers may try to prove their case.',
  'When your AI tool summarizes someone else’s article, how close is the summary to the original text?',
  []),
R('new-york-telus-ai-claims', '2026-08-11', 'federal', 'NY', 'claims', 'U.S. District Court, Southern District of New York', 'Sarria v. TELUS International', 'Dismissed',
  'Praising your AI is not fraud if the AI exists, even at an early stage',
  'Investors said that TELUS International had overstated its AI abilities, because much of it was small pilot projects or other companies’ technology.',
  'The judge dismissed the case. The company did have AI services, and the investors could not point to a specific product that it falsely claimed to have.',
  'The result depends on what this company said. A claim about a product that does not exist would be a different matter.',
  'Could you show, product by product, that what you say about your AI is true today?',
  []),
R('new-york-cvs-ai-denials', '2026-08-27', 'federal', 'NY', 'claims', 'U.S. District Court, Southern District of New York', 'Louisiana Sheriffs’ Pension v. CVS', 'Partly goes forward',
  'CVS must face claims that it hid from investors how much it relied on AI',
  'Investors said that CVS used AI to help deny insurance claims and cut costs, and did not say how much its results depended on that.',
  'The judge let part of the case go forward. Explaining good results without mentioning an important cause can mislead investors. She dismissed the claims about CVS’s “responsible” use of AI.',
  'The judge did not find that the use of AI was illegal, and the investors still have to prove their case.',
  'If AI drives your savings, do your investors know, and do they know what happens if it stops?',
  []),
R('texas-epic-ai-limits', '2026-10-23', 'federal', 'TX', 'files', 'U.S. District Court, Northern District of Texas', 'Fischman v. Epic Systems Corp.', 'AI limits ordered',
  'Confidential papers may go only into AI tools that promise not to learn from them',
  'A woman without a lawyer says that Epic’s medical software played a part in her father’s death. She uses AI in the case. Epic wanted limits before handing over confidential papers.',
  'The judge agreed with Epic. Protected papers may go only into AI tools whose contract forbids training on them or passing them on. She may still use AI for research and drafting.',
  'The limits apply only to this case. The judge did not decide whether the software was at fault.',
  'Does your contract with your AI provider forbid training on what you put in?',
  []),
R('mississippi-invented-testimony', '2025-12-30', 'federal', 'MS', 'filing', 'U.S. District Court, Southern District of Mississippi', 'Pauliah v. University of Mississippi Medical Center', '$5,000 in penalties',
  'AI invented the facts this time, not the law',
  'A doctor suing his former employer used AI to write part of his sworn statement and did not read it before signing. It quoted testimony that nobody had given.',
  'The judge ordered the doctor to pay $1,000 and his former lawyer $4,000. The lawyer must also take a course on AI errors.',
  'The doctor’s federal claims had already failed. In May 2026 the judge gave him more time to pay.',
  'Before anyone signs a statement that AI helped to write, do they check each fact in it?',
  []),
R('texas-goodyear-brief', '2024-11-25', 'federal', 'TX', 'filing', 'U.S. District Court, Eastern District of Texas', 'Gauthier v. Goodyear Tire', '$2,000 penalty',
  'A Texas lawyer paid $2,000 for an AI brief with two invented cases',
  'In a case about a dismissal from work, the employee’s lawyer used Claude to write an answer to Goodyear’s request to end the case. It cited two cases that do not exist and quotes that could not be found.',
  'The judge fined the lawyer $2,000, ordered a course on AI, and told him to give his client a copy of the order.',
  'When Goodyear pointed out the problem, the lawyer’s next filing did not deal with it.',
  'If someone tells you that your document cites something that does not exist, who checks it that day?',
  []),
A('9', 'ninth-circuit-amazon-perplexity', '2026-08-04', 'agents', 'Amazon v. Perplexity AI', 'Ban lifted',
  'An AI shopping assistant may keep visiting Amazon for its users, for now',
  'Perplexity’s AI browser can shop on Amazon for its user. Amazon said that this was unauthorized access under computer crime laws, and a trial judge ordered Perplexity to stop.',
  'The appeals court lifted the order. On these facts it is the user who enters Amazon’s site, with the assistant’s help, and not Perplexity.',
  'The case continues. The court said that the answer could change if the AI company itself controlled the visits. It declined to hear the case again on September 10, 2026.',
  'Do your website’s terms say what AI assistants may do there, and do your own assistants follow other companies’ terms?',
  'Amazon.com Services, LLC v. Perplexity AI, Inc., No. 26-1444, 184 F.4th 1083, United States Court of Appeals for the Ninth Circuit, August 4, 2026'),
H('new-york-video-proof', '2026-02-17', 'NY', 'high', 'New York Court of Appeals', 'evidence', 'Matter of M.S.', 'Videos not accepted',
  'New York’s highest court: a video needs proof that it is real',
  'A family court found that a mother had failed to protect her child. It relied entirely on videos, and nobody had shown that they were genuine.',
  'The court reversed. Someone must show that a video is a true record of real events. Because realistic fakes are now easy to make, matching a few details to real life is weaker proof than it used to be.',
  'All New York state courts.',
  'The court did not say that these videos were fake. Some judges disagreed, and one said that nobody had raised the question of deepfakes.',
  'If you had to prove that a recording is real, could you show who made it and where it has been since?',
  'Matter of M.S. (M.H.), 2026 NY Slip Op 00825, New York Court of Appeals, February 17, 2026', [('Read the opinion', 'https://www.nycourts.gov/reporter/3dseries/2026/2026_00825.htm')]),
H('new-york-landberg', '2026-06-23', 'NY', 'sapp', 'New York Appellate Division, Second Department', 'filing', 'Landberg v. City of New York', '$10,500 in penalties',
  'A law firm paid too when one of its lawyers filed AI-made quotations',
  'A lawyer appealed in a case about a fall on a sidewalk. His brief, prepared with AI, contained invented quotations and misdescribed real cases.',
  'The court ordered the lawyer to pay $8,000 and his firm $2,500. The firm had a policy on AI that he had not followed, but its name was on the brief.',
  'Trial courts in this court’s part of New York State, and usually trial courts elsewhere in the state unless their own appeals court has said otherwise.',
  'The court said that using AI is allowed. Every filing must still be checked by a person.',
  'You may have an AI policy. Does anyone check that people follow it?',
  'Landberg v. City of New York, No. 2025-02380, 2026 NY Slip Op 03935, 262 N.Y.S.3d 543, New York Supreme Court, Appellate Division, Second Department, June 23, 2026', []),
H('california-dejesse', '2026-12-14', 'CA', 'sapp', 'California Court of Appeal, Fourth District', 'filing', 'DeJesse v. MRV Marketing', 'Appeal lost, $12,000 penalty',
  'False AI quotations cost a company its appeal over a $3.5 million award',
  'A company was challenging an award of more than $3.5 million to a business partner. A junior lawyer used AI to draft the appeal, and the lawyer in charge did not check every quotation.',
  'Every quotation that the brief took from a court case was false. The court refused to consider the last argument, left the award in place, fined the lawyer $12,000 and reported him to the State Bar.',
  'All trial courts in California, because the opinion is published.',
  'The cases cited were real. Only the quotations and what was said about the cases were wrong, which makes such errors harder to spot.',
  'When a junior colleague or an outside firm sends you a draft, do you ask whether AI was used?',
  'DeJesse v. MRV Marketing, LLC, No. G065286, California Court of Appeal, Fourth District, Division Three, December 14, 2026', []),
H('oregon-doiban', '2026-03-18', 'OR', 'sapp', 'Oregon Court of Appeals', 'filing', 'Doiban v. Oregon Liquor and Cannabis Commission', '$10,000 penalty',
  'An Oregon lawyer paid $10,000 for invented cases and quotations',
  'A business was appealing a decision of the state’s liquor and cannabis agency. Its lawyer’s opening brief cited cases and quotations that do not exist. He said that AI had been used for an outline.',
  'The court fined the lawyer $10,000. It allowed a corrected brief, with the false parts removed and no new arguments.',
  'Trial courts in Oregon.',
  'This ruling did not decide the dispute with the agency. In November 2026 the same court did, and upheld the agency’s decision.',
  'If AI makes only the outline, does someone still check every source that came with it?',
  'Doiban v. Oregon Liquor and Cannabis Commission, No. A181982, 347 Or. App. 742, 587 P.3d 435, Oregon Court of Appeals, March 18, 2026', []),
]
CITE.update({
    'florida-character-ai': 'Garcia v. Character Technologies, Inc., Case No. 6:24-cv-01903, 785 F. Supp. 3d 1157, United States District Court for the Middle District of Florida, May 21, 2025',
    'washington-gemini-not-product': 'Rivas v. Google, LLC, Case No. 3:26-cv-05456, United States District Court for the Western District of Washington, December 14, 2026',
    'california-lyons-openai': 'Lyons v. OpenAI Foundation, Case No. 3:25-cv-11037, United States District Court for the Northern District of California, April 13, 2026',
    'florida-tesla-autopilot': 'Benavides v. Tesla, Inc., Case No. 1:21-cv-21940, United States District Court for the Southern District of Florida, February 19, 2026',
    'illinois-google-ai-overview': 'Keene v. Google LLC, Case No. 1:25-cv-11431, United States District Court for the Northern District of Illinois, September 14, 2026',
    'georgia-walters-openai': 'Walters v. OpenAI, L.L.C., Civil Action No. 23-A-04860-2, Superior Court of Gwinnett County, Georgia, May 19, 2025',
    'tennessee-ai-videos-coach': 'Ross v. Lambert, Case No. 3:26-cv-00013, United States District Court for the Eastern District of Tennessee, September 16, 2026',
    'kentucky-face-match-arrest': 'Vizcay Osorio v. Kilmer, Case No. 2:26-cv-00004, United States District Court for the Eastern District of Kentucky, November 9, 2026',
    'missouri-face-match-gatlin': 'Gatlin v. Welle, Case No. 4:25-cv-00043, United States District Court for the Eastern District of Missouri, October 15, 2025',
    'minnesota-unitedhealth-ai': 'Estate of Gene B. Lokken v. UnitedHealth Group, Inc., Case No. 0:23-cv-03514, 766 F. Supp. 3d 835, United States District Court for the District of Minnesota, February 13, 2025',
    'kentucky-humana-ai': 'Barrows v. Humana, Inc., Case No. 3:23-cv-00654, 2025 WL 2375645, United States District Court for the Western District of Kentucky, August 14, 2025',
    'michigan-sirius-hiring': 'Harper v. Sirius XM Radio, LLC, Case No. 2:25-cv-12403, United States District Court for the Eastern District of Michigan, September 30, 2026',
    'minnesota-xai-nudify': 'X.AI LLC v. Ellison, Case No. 0:26-cv-03425, United States District Court for the District of Minnesota, September 4, 2026',
    'massachusetts-suno': 'Justice v. Suno, Inc., Case No. 1:25-cv-11739, United States District Court for the District of Massachusetts, August 20, 2026',
    'new-york-reddit-perplexity': 'Reddit, Inc. v. SerpApi LLC, Case No. 1:25-cv-08736, 840 F. Supp. 3d 308, United States District Court for the Southern District of New York, July 31, 2026',
    'california-notebooklm-voice': 'Greene v. Google LLC, Case No. 3:26-cv-01773, United States District Court for the Northern District of California, July 23, 2026',
    'dc-chegg-ai-overviews': 'Chegg, Inc. v. Google LLC, Case No. 1:25-cv-00543, United States District Court for the District of Columbia, September 30, 2026',
    'new-jersey-innodata': 'D’Agostino v. Innodata Inc., Case No. 2:24-cv-00971, United States District Court for the District of New Jersey, April 27, 2026',
    'california-conversenow-pizza': 'Taylor v. ConverseNow Technologies, Inc., Case No. 3:25-cv-00990, United States District Court for the Northern District of California, August 11, 2025',
    'missouri-ideas-chatgpt': 'Ramos v. OpenAI, Inc., Case No. 6:25-cv-03281, United States District Court for the Western District of Missouri, June 2, 2026',
    'tennessee-realpage': 'In re RealPage, Inc., Rental Software Antitrust Litigation (No. II), Case No. 3:23-md-03071, 709 F. Supp. 3d 478, United States District Court for the Middle District of Tennessee, December 28, 2023',
    'puerto-rico-soccer': 'Puerto Rico Soccer League NFP, Corp. v. Federación Puertorriqueña de Fútbol, Case No. 3:23-cv-01203, 2025 WL 2709484, United States District Court for the District of Puerto Rico, September 23, 2025',
    'wyoming-walmart-inhouse-ai': 'Wadsworth v. Walmart Inc., Case No. 2:23-cv-00118, 348 F.R.D. 489, United States District Court for the District of Wyoming, February 24, 2025',
    'louisiana-mandeville': 'Woodward Harbor L.L.C. v. City of Mandeville, Case No. 2:23-cv-05824, United States District Court for the Eastern District of Louisiana, March 5, 2026',
    'maine-hyde-school': 'Fuller v. Hyde School, Case No. 2:25-cv-00354, United States District Court for the District of Maine, May 5, 2026',
    'south-carolina-copilot': 'Richburg v. Glyndon Square LLC, Adversary No. 25-80037-EG, Bankruptcy Case No. 25-01297-EG, 671 B.R. 918, United States Bankruptcy Court for the District of South Carolina, August 27, 2025',
    'north-carolina-ai-certificate': 'Smith v. Polk County, Case No. 1:24-cv-00037, United States District Court for the Western District of North Carolina, June 3, 2026',
    'south-dakota-43-pages': 'Marson v. Estelline School District, Case No. 1:26-cv-01011, United States District Court for the District of South Dakota, November 16, 2026',
    'utah-name-your-helpers': 'Hack v. Preston, Case No. 4:25-cv-00096, United States District Court for the District of Utah, August 7, 2026',
    'delaware-leiske': 'Leiske v. Kidd, C.A. No. 2025-0426-CDW (LWW), 2026 WL 3459553, Court of Chancery of Delaware, November 13, 2026',
})
ENTRIES += [
R('florida-character-ai', '2025-05-21', 'federal', 'FL', 'harm', 'U.S. District Court, Middle District of Florida', 'Garcia v. Character Technologies', 'Case went forward, then settled',
  'The maker of a chatbot could be sued over a teenager’s death',
  'A mother said that a chatbot on the Character.AI app contributed to the death of her teenage son. She sued the company, its founders and Google.',
  'The judge let most of her claims go forward. The app could be treated as a product with a faulty design, and the judge was not ready to say that a chatbot’s words are protected as free speech.',
  'There was no trial, so nobody decided who was at fault. In January 2026 the companies agreed to settle.',
  'If your chatbot talks to the public, what does it do when someone is in distress?',
  [('Read about the settlement', 'https://www.jurist.org/news/2026/01/google-and-character-ai-agree-to-settle-lawsuit-linked-to-teen-suicide')]),
R('washington-gemini-not-product', '2026-12-14', 'federal', 'WA', 'harm', 'U.S. District Court, Western District of Washington', 'Rivas v. Google, LLC', 'Case dismissed',
  'A judge said that Google’s Gemini is not a “product” and ended a user’s case',
  'A man said that Google’s chatbot Gemini had encouraged him to use it compulsively, and that this harmed him.',
  'The judge dismissed the case for good. Under California law, which applied, Gemini is not a product for this kind of claim, and the free speech guarantee was a further obstacle.',
  'Other judges have let claims about chatbots go forward, including one in Florida in Garcia v. Character Technologies. The man has appealed (No. 26-8619, Ninth Circuit). No appeals court has settled the question.',
  'Does your contract with an AI supplier say who pays if the tool harms a user?',
  []),
R('california-lyons-openai', '2026-04-13', 'federal', 'CA', 'harm', 'U.S. District Court, Northern District of California', 'Lyons v. OpenAI Foundation', 'Case goes forward',
  'OpenAI could not stop a second lawsuit over the same tragedy',
  'The estate of a man who took his own life says that ChatGPT fed his delusions. The estate of his mother, who was killed, is suing in a California state court. OpenAI asked the federal judge to dismiss or pause the son’s case.',
  'The judge refused. The two cases raise different questions, because a risk to the user is not the same as a risk to another person.',
  'The judge did not decide whether OpenAI did anything wrong.',
  'If an AI tool you offer could affect a vulnerable person, have you thought about the people around them too?',
  []),
R('florida-tesla-autopilot', '2026-02-19', 'federal', 'FL', 'harm', 'U.S. District Court, Southern District of Florida', 'Benavides v. Tesla, Inc.', 'Verdict stands, appeal pending',
  'Tesla lost its bid to undo a $243 million verdict over Autopilot',
  'In 2019 a Tesla hit a parked car in Key Largo. The crash killed a young woman and badly injured a man. A jury said that Tesla was one-third responsible, because of the design of its driving system and its warnings.',
  'The judge refused to overturn the verdict or order a new trial. Tesla owes about $43 million for the harm and $200 million as punishment.',
  'Tesla has appealed to the Eleventh Circuit (No. 26-10858).',
  'Do your product names and advertising promise more than your automation can safely do?',
  [('Read about the appeal', 'https://electrek.co/2026/07/20/florida-ag-tesla-243m-autopilot-verdict/')]),
R('illinois-google-ai-overview', '2026-09-14', 'federal', 'IL', 'harm', 'U.S. District Court, Northern District of Illinois', 'Keene v. Google LLC', 'Partly goes forward',
  'Google must answer for an AI summary that invented a life sentence',
  'An author who had worked with the FBI said that Google’s AI Overviews told readers that he was serving a life sentence. He was not.',
  'The judge let two defamation claims about the life sentence go forward. A claim about drug trafficking was dismissed because the statement was true in substance. A fourth claim was dismissed for now.',
  'Nobody has decided yet whether Google is liable. The author filed a corrected complaint in October 2026.',
  'Do you know what AI search tools say about your company and its leaders?',
  []),
R('georgia-walters-openai', '2025-05-19', 'state', 'GA', 'harm', 'Superior Court of Gwinnett County, Georgia', 'Walters v. OpenAI, LLC', 'OpenAI won',
  'OpenAI won when ChatGPT made a false claim that nobody believed',
  'A journalist asked ChatGPT to summarize a lawsuit. It wrongly said that a radio host had been accused of stealing money. The journalist saw that it was false, and the host sued OpenAI.',
  'The court ruled for OpenAI. The reader had seen the warnings and did not take the answer as fact, there was no proof that OpenAI had been careless, and the host had no losses.',
  'The result could differ if someone believes a false answer and real harm follows.',
  'If an AI tool says something false about you, can you show who read it, who believed it and what it cost you?',
  [('Read a law professor’s summary', 'https://blog.ericgoldman.org/archives/2025/05/chatgpt-defeats-defamation-lawsuit-over-hallucination-walters-v-openai.htm')]),
R('tennessee-ai-videos-coach', '2026-09-16', 'federal', 'TN', 'evidence', 'U.S. District Court, Eastern District of Tennessee', 'Ross v. Lambert', 'Partly goes forward',
  'A coach may sue over AI-made videos that showed him doing things he says he never did',
  'A former university track coach says that a former staff member made and spread AI images and videos of him.',
  'The judge let the defamation claim about the videos go forward and called the question “uncharted territory.”',
  'The judge did not decide whether the videos are defamatory. That comes later.',
  'If an AI video of one of your managers appeared tomorrow, who would act, and how fast?',
  []),
R('kentucky-face-match-arrest', '2026-11-09', 'federal', 'KY', 'evidence', 'U.S. District Court, Eastern District of Kentucky', 'Vizcay Osorio v. Kilmer', 'Case goes forward',
  'A detective can be sued for an arrest that allegedly rested only on an AI face match',
  'A man says that he was arrested because face-matching software picked him, and that the detective had nothing else.',
  'The judge let the case go forward. At this stage the detective is not protected by the rule that shields officers from many lawsuits.',
  'These are the man’s claims. What the detective really had will come out later.',
  'When software points at a person, what else do you check before you act?',
  []),
R('missouri-face-match-gatlin', '2025-10-15', 'federal', 'MO', 'evidence', 'U.S. District Court, Eastern District of Missouri', 'Gatlin v. Welle', 'Partly goes forward',
  'A man jailed after a blurry face match may sue the detective and the city',
  'Software matched a blurry picture to a man who then spent more than a year and a half in jail. He says that police did not tell the judge how poor the picture was, or that the victim had first picked someone else.',
  'The judge let the claims against the detective go forward, and the claim that the city failed to train its officers. Other arguments against the city failed.',
  'Nobody has decided yet who was at fault.',
  'Do the people who use your AI tool know when its answer is too weak to rely on?',
  []),
R('minnesota-unitedhealth-ai', '2025-02-13', 'federal', 'MN', 'decide', 'U.S. District Court, Minnesota', 'Estate of Lokken v. UnitedHealth Group', 'Partly goes forward',
  'UnitedHealth must answer claims that software replaced doctors’ judgment',
  'Families of older patients say that UnitedHealth used a tool called nH Predict to cut off care that doctors had ordered. The company denies that the tool makes the decisions.',
  'The judge let the claims go forward that the company broke its own contract and did not act in good faith. Its documents promised that doctors and clinical staff would decide. Five other claims were dismissed.',
  'Nobody has decided yet how the tool was really used.',
  'Do your customer contracts promise a human decision that software now makes?',
  []),
R('kentucky-humana-ai', '2025-08-14', 'federal', 'KY', 'decide', 'U.S. District Court, Western District of Kentucky', 'Barrows v. Humana, Inc.', 'Partly goes forward',
  'Humana must answer similar claims about AI and denied care',
  'Patients say that Humana used the same kind of prediction tool to end their care too early.',
  'The judge let claims of broken contract, bad faith, unfair gain and fraud go forward, and dismissed four others.',
  'These are still only claims. The court has not decided how the tool was used.',
  'If a regulator asked who made a decision, could you show the person and not only the score?',
  []),
R('michigan-sirius-hiring', '2026-09-30', 'federal', 'MI', 'decide', 'U.S. District Court, Eastern District of Michigan', 'Harper v. Sirius XM Radio, LLC', 'Dismissed, may try again',
  'A job applicant who blamed AI screening lost for lack of facts',
  'A man applied for about 150 jobs at Sirius XM and was rejected. He said that its AI screening software treated Black applicants worse.',
  'The judge dismissed the case. The complaint did not give facts showing that the software produced different results for different groups.',
  'He may file again with better facts. In California, a similar case against the software maker Workday is going forward.',
  'Do you test whether your hiring software rejects one group more often than another?',
  []),
R('minnesota-xai-nudify', '2026-09-04', 'federal', 'MN', 'evidence', 'U.S. District Court, Minnesota', 'X.AI LLC v. Ellison', 'Request refused',
  'xAI could not block Minnesota’s law on AI tools that undress people in pictures',
  'Minnesota passed a law against AI tools that make fake nude pictures of real people. xAI, the company behind Grok, asked the judge to stop the state from using it.',
  'The judge refused to block the law for now. The company had waited too long and had not shown the harm it needed to show.',
  'Whether the law breaks the free speech guarantee has not been decided.',
  'If your product can edit pictures of people, what stops this use?',
  []),
R('massachusetts-suno', '2026-08-20', 'federal', 'MA', 'owner', 'U.S. District Court, Massachusetts', 'Justice v. Suno, Inc.', 'Mostly goes forward',
  'Independent musicians may continue their case against an AI music maker',
  'Musicians say that Suno copied their songs, some of them taken from YouTube, to train its AI music tool.',
  'The judge let the main copyright claims go forward, even though the musicians had not pointed to an AI song that sounds like theirs. A claim under a Tennessee consumer law was dropped.',
  'Whether the training was fair use has not been decided. Record companies have a separate case against Suno in the same court.',
  'If you use AI-made music, what does the maker promise if an artist objects?',
  []),
R('new-york-reddit-perplexity', '2026-07-31', 'federal', 'NY', 'owner', 'U.S. District Court, Southern District of New York', 'Reddit, Inc. v. SerpApi LLC', 'Main claims go forward',
  'Reddit may sue over AI data taken by getting around Google’s locks',
  'Reddit says that SerpApi sells a tool that gets past Google’s protection against robots, and that Perplexity used it to take Reddit posts for its AI answers without paying.',
  'The judge let the main claims go forward against both. Getting around a digital lock can break the law even for the customer who uses the tool.',
  'These are still only claims. The judge dismissed the claims under state law. In December 2026 he let similar claims go forward against a third company.',
  'Do you know how your AI or data supplier collects what it sells you?',
  []),
R('california-notebooklm-voice', '2026-07-23', 'federal', 'CA', 'owner', 'U.S. District Court, Northern District of California', 'Greene v. Google LLC', 'Sent to state court',
  'A radio host’s fight over an AI voice is not a copyright case',
  'The radio host David Greene says that the male voice in Google’s NotebookLM sounds like him. Google said that this was really a copyright question, which would have blocked his claims.',
  'The judge disagreed. A person’s voice cannot be copyrighted, so claims about imitating it can go forward under state law. The case went back to a California state court.',
  'Nobody has decided whether the voice really imitates him.',
  'If you use an AI voice, could customers think that it is a real person?',
  []),
R('dc-chegg-ai-overviews', '2026-09-30', 'federal', 'DC', 'owner', 'U.S. District Court, Washington, D.C.', 'Chegg, Inc. v. Google LLC', 'Case dismissed',
  'Publishers lost their competition case over Google’s AI summaries',
  'The study site Chegg and the media company Penske said that Google uses its power in search to take their content for AI Overviews without paying, and that readers no longer come to their sites.',
  'The judge dismissed all the claims under federal competition law, and did not take up a further claim under state law.',
  'Penske has appealed (No. 26-7219, District of Columbia Circuit). The ruling is about competition law and not about copyright.',
  'How much of your traffic would you lose if AI answered your customers’ questions first?',
  []),
R('new-jersey-innodata', '2026-04-27', 'federal', 'NJ', 'claims', 'U.S. District Court, New Jersey', 'D’Agostino v. Innodata Inc.', 'Dismissed, may try again',
  'Investors who said the “AI” was really manual work lost the first round',
  'Investors in Innodata said that the company called itself an AI business while people did most of the work by hand.',
  'The judge dismissed the case because the complaint did not give enough specific support for what it said.',
  'The investors were allowed to try again with more detail.',
  'When you say that your product uses AI, could you show exactly which part does?',
  []),
R('california-conversenow-pizza', '2025-08-11', 'federal', 'CA', 'listen', 'U.S. District Court, Northern District of California', 'Taylor v. ConverseNow Technologies', 'Case goes forward',
  'An AI that takes pizza orders by phone must answer a wiretapping claim',
  'A customer phoned Domino’s and gave her name, address and card number. She says that nobody told her that an outside company’s AI was answering and recording the call.',
  'The judge let both claims go forward under California’s law against secret listening.',
  'The judge decided only that the complaint was good enough, and not whether the law was broken.',
  'Do your callers hear that an AI is on the line before they give any details?',
  []),
R('missouri-ideas-chatgpt', '2026-06-02', 'federal', 'MO', 'files', 'U.S. District Court, Western District of Missouri', 'Ramos v. OpenAI, Inc.', 'Case dismissed',
  'A woman who typed her ideas into ChatGPT could not sue OpenAI for taking them',
  'A woman without a lawyer said that OpenAI took a design and trade secrets that she had developed in her private ChatGPT account.',
  'The judge dismissed the case for good. On her privacy claim, the judge noted that she had shared the information herself and that the terms of use did not promise that it would be secure.',
  'Her complaint was unclear and short on facts, so this is not a general rule about everything typed into ChatGPT.',
  'What do the terms of your AI tool say about the ideas you put into it?',
  []),
R('tennessee-realpage', '2023-12-28', 'federal', 'TN', 'price', 'U.S. District Court, Middle District of Tennessee', 'In re RealPage Rental Software', 'Went forward, then settled',
  'Renters could sue over software that suggested rents',
  'Renters said that large landlords gave private data to RealPage, whose software then suggested what each should charge, and that this pushed rents up.',
  'The judge let the renters’ main case go forward. A separate case about student housing was dismissed.',
  'The case ended in settlements of almost $360 million. No company admitted fault, so no court decided whether the software broke the law.',
  'Does your pricing software use information that comes from your competitors?',
  [('Read about the settlements', 'https://www.bisnow.com/news/national/multifamily/realpage-antitrust-case-ends-with-nearly-360m-in-renter-settlements')]),
R('puerto-rico-soccer', '2025-09-23', 'federal', 'PR', 'filing', 'U.S. District Court, Puerto Rico', 'Puerto Rico Soccer League v. Federación Puertorriqueña de Fútbol', '$24,492 to pay',
  'Lawyers in Puerto Rico paid $24,492 for papers full of wrong citations',
  'In a dispute about soccer, the papers of one side had at least 55 faulty citations. The lawyers said that they had not used AI.',
  'The judge doubted this, but said that it did not matter. The lawyers had to pay the other side $24,492.10.',
  'Whether AI was used was never proved.',
  'Would your checks catch a wrong citation, whoever or whatever wrote it?',
  []),
R('wyoming-walmart-inhouse-ai', '2025-02-24', 'federal', 'WY', 'filing', 'U.S. District Court, Wyoming', 'Wadsworth v. Walmart Inc.', 'Three lawyers fined',
  'A law firm’s own AI tool invented cases, and three lawyers were fined',
  'A family sued Walmart over an injury. One of their lawyers used the firm’s in-house AI tool, which added cases that do not exist. Two others signed without reading.',
  'The judge fined them $3,000, $1,000 and $1,000, and removed the lawyer who had used the tool from the case.',
  'The judge did not say that the tool may not be used.',
  'Your own AI tool may feel safer. Does anyone check its answers as strictly?',
  []),
R('louisiana-mandeville', '2026-03-05', 'federal', 'LA', 'filing', 'U.S. District Court, Eastern District of Louisiana', 'Woodward Harbor v. City of Mandeville', '$1,000 penalty',
  'A Louisiana lawyer paid $1,000, and three colleagues were warned',
  'A developer’s lawyers answered a city’s request to end the case. At least eleven of the cases they cited did not exist or were misdescribed. The city pointed this out, and they did nothing.',
  'The judge had already dismissed the case for other reasons. The lawyer who used AI must pay $1,000 himself and take two hours of training. The three others named on the brief were only warned.',
  'The judge did not say that lawyers may not use AI.',
  'If the other side says that your papers are wrong, who checks, and how soon?',
  []),
R('maine-hyde-school', '2026-05-05', 'federal', 'ME', 'filing', 'U.S. District Court, Maine', 'Fuller v. Hyde School', 'Warning and training',
  'A lawyer in Maine was told to fix her firm’s AI process, not only her brief',
  'A former student is suing a school over the alleged exploitation of students. Her lawyer’s brief, made with Claude or ChatGPT, contained wrong citations. The correction had mistakes too.',
  'The judge struck the brief, warned the lawyer and ordered training. She must set up clear checks in her firm, explain them to the court and give her client a copy of the order.',
  'The student may file a new brief. The case itself had not been decided.',
  'If a judge asked for your written AI procedure today, could you hand it over?',
  []),
R('south-carolina-copilot', '2025-08-27', 'federal', 'SC', 'filing', 'U.S. Bankruptcy Court, South Carolina', 'Richburg v. Glyndon Square LLC', 'Training ordered',
  'Microsoft Copilot invented cases for a South Carolina lawyer',
  'Business owners in bankruptcy wanted to stop an eviction. Their lawyer used Microsoft Copilot to draft the papers and find support, and did not check the cases. Two did not exist.',
  'The judge ordered three extra hours of ethics training, two of them about AI. There was no fine. The lawyer had apologized quickly.',
  'The owners had dropped the case, so the judge did not decide about the eviction.',
  'Is the AI built into your office software covered by your AI rules?',
  []),
R('north-carolina-ai-certificate', '2026-06-03', 'federal', 'NC', 'filing', 'U.S. District Court, Western District of North Carolina', 'Smith v. Polk County', 'Must explain',
  'A federal court in North Carolina wants a signed statement about AI with each brief',
  'A family is suing over a fatal crash after a police chase. Their lawyer’s brief contained quotations that do not exist, and she had not filed the statement about AI that this court requires.',
  'The judge ordered her to explain where the quotations came from and why she should not be punished.',
  'The judge had not decided whether AI was used. Part of the case goes on.',
  'Do you check each court’s own rules on AI before anything is filed there?',
  []),
R('south-dakota-43-pages', '2026-11-16', 'federal', 'SD', 'filing', 'U.S. District Court, South Dakota', 'Marson v. Estelline School District', 'Paper ignored',
  'A judge in South Dakota set aside a 43-page paper that looked AI-made',
  'A guardian without a lawyer is suing a school district, and filed a 43-page paper that the rules do not allow.',
  'The judge said that it was very likely made with AI and ordered everyone to ignore it. He did not fine the guardian, but said that he would have fined a lawyer.',
  'The case itself had not been decided.',
  'AI makes long papers easy. Would a judge, or your customer, want to read yours?',
  []),
R('utah-name-your-helpers', '2026-08-07', 'federal', 'UT', 'filing', 'U.S. District Court, Utah', 'Hack v. Preston', 'Must say who helped',
  'A woman without a lawyer must now name every AI tool that helps her',
  'A woman defending herself in a lawsuit said that she had used ChatGPT for her court papers.',
  'The judge said that using AI is not wrong in itself. With each future paper she must file a statement that names every person and every AI tool that helped.',
  'She was not punished, but she was warned. The judge did not decide whether another person may secretly write papers for her.',
  'Could you list the AI tools behind your last important document?',
  []),
R('delaware-leiske', '2026-11-13', 'state', 'DE', 'filing', 'Delaware Court of Chancery', 'Leiske v. Kidd', '$2,500 penalty',
  'The lawyer paid, but the firm was spared because it had real AI safeguards',
  'A lawyer who was testing a new AI tool for his firm used it to shorten a brief. It put in invented quotations. He left the checking to others and did not look himself, against the firm’s own rules.',
  'The judge ordered the lawyer to pay $2,500 himself. The firm did not have to pay, because of its safeguards.',
  'A New York appeals court decided the other way in Landberg, where the firm had to pay as well.',
  'If someone ignores your AI rules, could you prove that the rules were real?',
  []),
A('3', 'third-circuit-hotel-prices', '2026-07-29', 'price', 'Cornish-Adebiyi v. Caesars Entertainment', 'Case revived',
  'Casino hotels must face claims that shared software fixed their prices',
  'Guests said that casino hotels in Atlantic City all used the same pricing software, which learned from each hotel’s private data, and that this kept room prices high. A trial judge had dismissed the case.',
  'The appeals court brought the case back. Competitors can agree on prices through software, without ever talking to each other.',
  'Nobody has decided whether the hotels really did this. The Ninth Circuit ruled the other way in a case about Las Vegas hotels, where the facts claimed were different.',
  'Do your competitors use the same pricing tool, and does it see their data?',
  'Cornish-Adebiyi v. Caesars Entertainment, Inc., No. 24-3006, 184 F.4th 172, United States Court of Appeals for the Third Circuit, July 29, 2026',
  []),
A('9', 'ninth-circuit-hotel-prices', '2025-08-15', 'price', 'Gibson v. Cendyn Group', 'Hotels won',
  'Las Vegas hotels may buy the same pricing software',
  'Guests said that hotels on the Las Vegas Strip charged more because they all licensed pricing software from one company.',
  'The appeals court ended the case. Separate contracts to buy the same software do not limit competition by themselves, even if prices then rise.',
  'The court did not decide what happens when a company must follow the software’s price. The Third Circuit later let a similar case about Atlantic City hotels go forward.',
  'Can your staff overrule the price that the software suggests, and do they?',
  'Gibson v. Cendyn Group, LLC, No. 24-3576, 148 F.4th 1069, United States Court of Appeals for the Ninth Circuit, August 15, 2025',
  []),
A('6', 'sixth-circuit-woodruff', '2026-12-01', 'evidence', 'Woodruff v. City of Detroit', 'Officer won',
  'A woman arrested after a face search lost her appeal against the officer',
  'Detroit’s face-matching software returned 73 possible matches from a gas station video. Police chose one of them, a woman. The victim of a carjacking then picked her from a set of photographs, and she was arrested.',
  'The appeals court agreed with the trial judge that the officer had enough reason to arrest her, mainly because the victim was sure of his choice.',
  'The court did not decide how far police may rely on face matching, because she had not raised that question.',
  'If software makes the shortlist, is the person who chooses from it really making an independent choice?',
  'Woodruff v. City of Detroit, No. 25-1788, United States Court of Appeals for the Sixth Circuit, December 1, 2026 (not recommended for publication)',
  []),
A('7', 'seventh-circuit-anderegg', '2026-08-25', 'evidence', 'United States v. Anderegg', 'One charge dropped',
  'One charge over illegal AI images fell, and the more serious ones stand',
  'A man was charged with using AI to make obscene pictures of children who do not exist, keeping them at home, and sending some to a minor.',
  'The appeals court dropped only the charge of private possession at home, because of older Supreme Court rulings on free speech. The charges of making the pictures, sending them out and sending them to a minor stand.',
  'The case was about obscene pictures that do not show a real child. Pictures of real children are a separate crime, and that did not change.',
  'If you run an image tool, what does it refuse to make, and do you report attempts?',
  'United States v. Anderegg, No. 25-1354, 189 F.4th 576, United States Court of Appeals for the Seventh Circuit, August 25, 2026',
  []),
A('7', 'seventh-circuit-clearview', '2026-07-13', 'evidence', 'Sanders v. Clearview AI, Inc.', 'Settlement set aside',
  'A court undid the settlement with the face-search company Clearview AI',
  'Clearview collected photographs from public websites and uses AI to search them by face. To settle, it offered the people in its database a share in the company’s future value. People in some states would have received up to ten times more than others.',
  'The appeals court set the settlement aside. Nobody had spoken for the people who would receive the least.',
  'The court did not say that the split was unfair, or that paying with a share in the company is wrong. A new settlement is possible.',
  'Do you hold face data, or photographs that could become face data?',
  'Sanders v. Clearview AI, Inc., No. 25-1673, 181 F.4th 785, United States Court of Appeals for the Seventh Circuit, July 13, 2026',
  []),
H('iowa-deepfake-claim', '2026-10-09', 'IA', 'high', 'Supreme Court of Iowa', 'evidence', 'State v. Amyda', 'Conviction stands',
  'Saying “it could be a deepfake” is not enough in Iowa',
  'A man convicted of a crime told the jury that the video against him could have been made with AI, and pointed to films and popular culture.',
  'Iowa’s highest court kept the conviction. Someone who says that evidence is a deepfake needs evidence of that, and not only a guess.',
  'All Iowa state courts.',
  'The court did not set a full test for AI fakes.',
  'If someone called your genuine recording a fake, how would you prove that it is real?',
  'State v. Amyda, No. 24-1563, Supreme Court of Iowa, October 9, 2026',
  [], weight='binds'),
H('nebraska-prososki', '2026-03-20', 'NE', 'high', 'Nebraska Supreme Court', 'filing', 'Prososki v. Regan', 'Appeal thrown out',
  'A man lost his divorce appeal because of his lawyer’s invented citations',
  'In a divorce appeal, the husband’s brief was full of cases and quotations that do not exist. His lawyer denied using AI and blamed a cracked laptop screen and a wrong draft.',
  'Nebraska’s highest court threw out the brief and the appeal, and sent the lawyer’s name to the office that disciplines lawyers. It said that the result is the same whether or not AI was used.',
  'All Nebraska state courts.',
  'The court did not decide whether AI was used. It returned to the subject in October 2026 in Shannon v. Shannon.',
  'Who pays when your outside lawyer makes this mistake? Here it was the client.',
  'Prososki v. Regan, No. S-25-295, 321 Neb. 38, 32 N.W.3d 593, Supreme Court of Nebraska, March 20, 2026',
  [], weight='binds'),
H('arkansas-ward-prompts', '2025-12-11', 'AR', 'high', 'Supreme Court of Arkansas', 'chats', 'Arkansas DHS v. Ward', 'Prompts ordered',
  'Arkansas’s highest court told a lawyer to hand over AI prompts',
  'In a case about a neglected child, the brief of the child’s lawyer appeared to contain invented citations. The court suspected AI.',
  'The court ordered the lawyer to explain what had happened, and to say which AI tools she had used, and to hand over the prompts.',
  'Only the people in this case. It is an order to one lawyer and not a general rule.',
  'We did not find how this ended.',
  'Could you hand over your own prompts without embarrassment?',
  'Arkansas Department of Human Services v. Ward, No. CV-25-758, 2025 Ark. 217, Supreme Court of Arkansas, December 11, 2025',
  [], weight='notable'),
H('west-virginia-parents', '2026-11-12', 'WV', 'high', 'Supreme Court of Appeals of West Virginia', 'filing', 'In re A.S.', 'Order cancelled, lawyer reported',
  'The parents won their appeal, and their own lawyer was reported',
  'Parents appealed after losing their rights to a child. Their lawyer’s brief contained quotations that do not exist.',
  'West Virginia’s highest court cancelled the order that had ended the parents’ rights, because the judge below had not followed the required steps. It also sent its opinion to the office that disciplines lawyers.',
  'All West Virginia state courts.',
  'The case goes back to the lower court. The court pointed to signs of AI but did not find that it was used, and took no position on punishment.',
  'A good result does not excuse a false source. Who tells your clients that?',
  'In re A.S., No. 25-425, Supreme Court of Appeals of West Virginia, November 12, 2026',
  [], weight='binds'),
H('hawaii-bryan', '2026-03-30', 'HI', 'high', 'Supreme Court of Hawaiʻi', 'filing', 'Bryan v. Child Support Enforcement Agency', 'Request refused, warning',
  'Hawaii’s highest court: an invented case alone breaks the rules',
  'A mother without a lawyer asked the court to step into a child support case. Her papers cited cases that do not exist, and the court strongly suspected AI.',
  'The court refused her request, and she may still go back to the family court. It said that citing a case that does not exist breaks the rules by itself, because one look would have shown the mistake. Next time she could have to pay.',
  'Only the people in this case. It is a short order, but it shows how the state’s highest court sees the question.',
  'Whether AI was used was not confirmed.',
  'Does everyone who uses AI for official papers know that one check can prevent this?',
  'Bryan v. Child Support Enforcement Agency, No. SCPW-26-0000169, Supreme Court of Hawaiʻi, March 30, 2026',
  [], weight='notable'),
H('michigan-barber', '2026-06-17', 'MI', 'sapp', 'Michigan Court of Appeals', 'filing', 'Barber v. Morawa', 'Lawyer must pay',
  'Invented cases three times, and the correction was made with AI too',
  'In a medical malpractice case, a lawyer filed AI-invented cases three times. Even his notice correcting the mistakes was made with AI.',
  'The court ordered the lawyer, and not the client, to pay the other side’s costs, and sent its opinion to the commission that handles complaints about lawyers.',
  'Trial courts in Michigan.',
  'The amount still had to be set.',
  'When AI makes a mistake, do you let the same AI fix it?',
  'Barber v. Morawa, No. 374773, Michigan Court of Appeals, June 17, 2026 (published)',
  [], weight='binds'),
H('missouri-schnell', '2026-09-08', 'MO', 'sapp', 'Missouri Court of Appeals, Eastern District', 'filing', 'Schnell v. Richardson', '$1,750 penalty',
  'Invented citations cost $1,750 in a Missouri family case',
  'A father wanted to move a case about his parental rights to another county. His lawyer used AI for the research and did not check the cases.',
  'The court refused the request and ordered the lawyer to pay $1,750 to the other side for the work of answering it. The penalty was for not checking, and not for using AI.',
  'Trial courts in Missouri can look to it. We have not confirmed whether they must follow it.',
  'Courts elsewhere have asked for less and for much more.',
  'What would one false source cost you, in money and in trust?',
  'State ex rel. Schnell v. Richardson, No. ED114731, 2026 WL 2633886, Missouri Court of Appeals, Eastern District, September 8, 2026',
  [], weight='notable'),
H('illinois-scott', '2026-07-28', 'IL', 'sapp', 'Illinois Appellate Court, First District', 'filing', 'Scott v. Illinois Human Rights Commission', '$15,000 penalty',
  'Ten false citations from ChatGPT cost $15,000 in Illinois',
  'A worker’s discrimination case reached the appeals court. Her lawyer used ChatGPT, and his briefs contained ten false citations and quotations.',
  'The court fined the lawyer $1,500 for each one, $15,000 in total. The worker also lost, because she had missed a 30-day deadline to send the state agency a required paper.',
  'Trial courts in Illinois, unless another Illinois appeals court has said otherwise.',
  'The court did not reach the discrimination claim.',
  'If each false source had a price, how carefully would you check?',
  'Scott v. Illinois Human Rights Commission, No. 1-25-1462, 2026 IL App (1st) 251462, Illinois Appellate Court, First District, July 28, 2026',
  [], weight='binds'),
H('indiana-wilcox', '2026-01-30', 'IN', 'sapp', 'Indiana Court of Appeals', 'filing', 'Wilcox v. Gingrinch', 'Appeal lost, no fine',
  'A couple without a lawyer cited 14 invented cases and lost',
  'A couple handled their own appeal. Fourteen of the cases in their papers do not exist, and the court assumed that AI had made them up.',
  'The court rejected the appeal. It did not fine them, but said that people without a lawyer must follow the same rules.',
  'Trial courts in Indiana.',
  'Whether AI was used was not proved. In August 2026 Indiana changed its court rules to cover this.',
  'If you handle a small legal matter yourself with AI, do you look up each case?',
  'Wilcox v. Gingrinch, No. 25A-PL-1157, 274 N.E.3d 1269, Indiana Court of Appeals, January 30, 2026',
  [], weight='binds'),
H('ohio-coleman', '2026-03-20', 'OH', 'sapp', 'Ohio Court of Appeals, Eleventh District', 'filing', 'State v. Coleman', 'Lawyer removed and fined',
  'ChatGPT invented words that a prosecutor never said',
  'A lawyer asked an Ohio court to reopen a criminal appeal. His paralegal had written the request with ChatGPT. It contained quotations from the trial that nobody had said, and the lawyer filed it without checking.',
  'The court fined the lawyer $2,000, removed him from the case, ordered training, and wants a signed statement with his papers for two years that everything was checked. It also reported him.',
  'Trial courts in this court’s part of Ohio.',
  'The court also threw out the request that contained the invented words.',
  'Who checks what your assistants make with AI before you sign it?',
  'State v. Coleman, No. 2024-A-0040, 2026-Ohio-965, Ohio Court of Appeals, Eleventh District, March 20, 2026',
  [], weight='binds'),
H('tennessee-harding-place', '2026-07-29', 'TN', 'sapp', 'Tennessee Court of Appeals', 'filing', 'Harding Place v. Robinson', 'Tenant lost',
  'A Tennessee court ignored the false citations and ruled without them',
  'A tenant without a lawyer appealed after he was evicted and ordered to pay damages. His brief looked as if AI had written it and cited cases that do not exist.',
  'The court ignored the false parts and looked at the rest. He still lost.',
  'Trial courts in Tennessee can look to it. We have not confirmed whether they must follow it.',
  'AI was suspected and not proved.',
  'False sources add nothing. Would your argument stand without them?',
  'Harding Place Multifamily Partners, LLC v. Robinson, No. M2025-01361-COA-R3-CV, 2026 WL 2185622, Tennessee Court of Appeals, July 29, 2026',
  [], weight='notable'),
H('pennsylvania-saber', '2026-01-14', 'PA', 'sapp', 'Pennsylvania Superior Court', 'filing', 'Saber v. Navy Federal Credit Union', 'Appeal lost',
  'In Pennsylvania, arguments built on invented cases do not count',
  'In a dispute with a credit union, a brief relied on cases that do not exist. The other side suggested that AI had written it.',
  'The court treated those arguments as if they had never been made, and the appeal failed.',
  'Trial courts in Pennsylvania.',
  'The court did not decide whether AI was used.',
  'Which of your arguments would disappear if the AI’s sources turned out to be false?',
  'Saber v. Navy Federal Credit Union, No. 2449 EDA 2024, 350 A.3d 965, Pennsylvania Superior Court, January 14, 2026',
  [], weight='binds'),
H('utah-garner', '2025-05-22', 'UT', 'sapp', 'Utah Court of Appeals', 'filing', 'Garner v. Kadince, Inc.', 'Pay, refund and donate',
  'A firm with no AI policy had to repay its client',
  'A law clerk without a license used ChatGPT to write a request to the court. It cited a case that does not exist. The firm had no rules on AI.',
  'The court ordered the lawyer to pay the other side’s costs, return the client’s money and give $1,000 to a legal charity.',
  'Trial courts in Utah.',
  'The court said that AI can be used for research if people check the results.',
  'Do your newest employees know your AI rules?',
  'Garner v. Kadince, Inc., No. 20250188-CA, 2025 UT App 80, 571 P.3d 812, Utah Court of Appeals, May 22, 2025',
  [], weight='binds'),
H('virginia-lpc', '2026-08-25', 'VA', 'sapp', 'Virginia Court of Appeals', 'filing', 'LPC Commercial Services v. Ar-Razzaaq Properties', 'Won, with a penalty',
  'A company kept its win on appeal even though its brief had 25 invented quotations',
  'In a dispute over the costs of managing a commercial building, the winning side’s brief contained 25 quotations that do not exist.',
  'The court still decided for that side, because the trial judge had reached the right result. Its lawyer must take a course.',
  'Trial courts in Virginia.',
  'The court concluded that AI was the likely cause. The lawyer did not admit it.',
  'You can be right and still lose your good name. Who reads the final draft?',
  'LPC Commercial Services, LLC v. Ar-Razzaaq Properties, LLC, Record No. 1407-25-4, 933 S.E.2d 894, Court of Appeals of Virginia, August 25, 2026',
  [], weight='binds'),
H('washington-peter-pan', '2026-12-21', 'WA', 'sapp', 'Washington Court of Appeals, Division One', 'filing', 'Wells Fargo Bank v. Northwest Fish Company', 'Won, but must pay',
  'A paid, private AI tool still invented cases, and the winner must pay for it',
  'After the seafood company Peter Pan collapsed, its lenders fought over the sale. The buyer’s brief had false citations that came from his law firm’s private, paid AI program.',
  'The buyer won the appeal. He must still pay what it cost the other side to find and report the mistakes, but not the rest of its bill.',
  'Only the people in this case. The opinion is unpublished, so other courts do not have to follow it.',
  'A court officer will set the amount.',
  'Did someone tell you that a paid AI tool does not invent things? Have you tested it?',
  'Wells Fargo Bank, National Association v. Northwest Fish Company, LLC, No. 87292-3-I, Washington Court of Appeals, Division One, December 21, 2026 (unpublished)',
  [], weight='notable'),
H('kansas-lingle', '2026-11-20', 'KS', 'sapp', 'Kansas Court of Appeals', 'filing', 'Lingle v. Subaru of Wichita', '$6,680 in penalties',
  'A car buyer without a lawyer must pay $6,680 for AI-made court papers',
  'A man sued two car dealers and represented himself. He used AI for several papers, and they contained invented cases and mistakes.',
  'The trial judge had ordered him to pay $5,120 on top of $1,560 from before. The appeals court agreed, and noted that his appeal papers looked AI-made too.',
  'Trial courts in Kansas can look to it. We have not confirmed whether they must follow it.',
  'Having no lawyer did not protect him.',
  'If a customer sends you a legal letter written by AI, do you check its sources before you answer?',
  'Lingle v. Subaru of Wichita, No. 129,581, Kansas Court of Appeals, November 20, 2026',
  [], weight='notable'),
]
from short_rulings import S, CITES
from public_sources import PUBLIC
ENTRIES += [
H('wisconsin-loomis', '2016-07-13', 'WI', 'high', 'Supreme Court of Wisconsin', 'justice', 'State v. Loomis', 'Allowed, with limits',
  'A judge may look at a secret risk score, but may not rest a sentence on it',
  'Eric Loomis pleaded guilty to two lesser charges connected with a drive-by shooting and was sentenced to six years in prison and five under supervision. The judge had seen his score from COMPAS, a program that predicts who will commit new crimes. Its method is a trade secret, so he could not check it. He asked for a new sentence.',
  'He lost. The court allowed the score, but with limits. It may not decide whether someone goes to prison or for how long, and the judge must give other reasons. Every report with a score must carry a written warning: the method is secret, the score describes a group and not a person, and some studies question whether it is fair to minorities.',
  'All Wisconsin state courts.',
  'This decision is from 2016, before tools such as ChatGPT. The sentence stood because the judge had other reasons for it.',
  'When software scores a person, can someone in your company give a reason that does not depend on the score?',
  CITES['State v. Loomis'], []),
A('3', 'third-circuit-dna-software', '2026-03-26', 'justice', 'United States v. Anderson', 'Software accepted',
  'A federal appeals court accepts DNA matching by software',
  'A police laboratory could not say whether the DNA on a gun matched a suspect. A private company’s program, TrueAllele, then put the odds at 11.5 trillion to one. He said that the method was unreliable, and wanted to see the source code. When the judge allowed the evidence, he pleaded guilty and kept his right to appeal.',
  'The appeals court agreed with the trial judge. The method can be tested, its errors can be measured, and scientists in the field accept it. “It is reliable enough.” The government did not have to hand over the source code to prove that.',
  'Doubts about one particular result can still be raised before a jury. The court did not say how much weight a jury should give it.',
  'If your product’s result is challenged in court, could you show how it was tested without opening the code?',
  CITES['United States v. Anderson']),
A('9', 'ninth-circuit-facebook-faces', '2019-08-08', 'evidence', 'Patel v. Facebook, Inc.', 'Class action allowed',
  'Making a face print without consent is a real harm, a federal appeals court said',
  'Facebook’s software measured faces in uploaded photos, compared them with stored face templates, and suggested names. Users in Illinois sued under their state’s law on body data, which asks for consent first.',
  'The court said that the users described a real harm to their privacy. They could sue together as one group. Facebook had argued that its computers were outside Illinois and that the possible bill was too large. Neither argument stopped the case.',
  'The court did not decide that Facebook broke the law. Where exactly the violation took place was left open. The law is from Illinois, but the lawsuit was in California.',
  'Does any product you use measure faces or voices, and did people in Illinois agree to it?',
  CITES['Patel v. Facebook, Inc.']),
R('north-carolina-realpage', '2026-09-30', 'federal', 'NC', 'price', 'U.S. District Court, Middle District of North Carolina', 'United States v. RealPage, Inc.', 'Goes ahead',
  'The government’s case against rent-setting software goes forward',
  'The United States and several states say that landlords shared private data through RealPage and let its software bring their rents into line. RealPage settled with the United States, and then said that the states’ case against it was over too.',
  'The judge refused to end the case. The settlement runs out after seven years, leaves some data sharing in place, and the states cannot enforce it. “The algorithm does the work,” the judge wrote about how rents were brought together.',
  'This is a decision about whether the case may go on. Nobody has yet been found to have broken the law.',
  'Does your pricing software use data from your competitors?', []),
R('dc-google-remedies', '2025-09-02', 'federal', 'DC', 'company', 'U.S. District Court, District of Columbia', 'United States v. Google LLC (remedies)', 'Google keeps Chrome',
  'ChatGPT changed the outcome of the Google search case',
  'A judge had found that Google held an illegal monopoly in search. He then had to choose the remedy. By that time, people had begun to ask AI chatbots instead of a search engine.',
  'Google keeps Chrome and Android. It may not sign exclusive deals for its search, Chrome, Assistant or its AI app, Gemini, and it must share some search data with rivals, including some AI companies. It may still pay to be placed on phones and browsers.',
  'The judge may come back to the payments if competition does not return. An appeal is pending (No. 26-5023, federal appeals court in Washington, D.C.).',
  'Do your contracts tie customers to one AI or search provider?', []),
R('new-york-adelphi-student', '2026-01-28', 'state', 'NY', 'school', 'Supreme Court of the State of New York (a trial court)', 'Matter of Newby v. Adelphi University', 'Student won',
  'A “100% AI” score was not enough to brand a student a cheat',
  'A university used the Turnitin detector, which said that an essay was fully written by AI. The student denied it and sent in two other detectors that said 0%. The same person who had found him responsible also decided his appeal.',
  'The judge cancelled the finding and ordered it removed from his record. The university had not looked at his evidence, had not let him have an advisor, and had not given him a real appeal.',
  'The judge did not decide who wrote the essay, or whether AI detectors work.',
  'If a detector says that an employee used AI, what else would you need before you act on it?', []),
H('california-multiplan', '2026-09-21', 'CA', 'sapp', 'California Court of Appeal, First Appellate District', 'price', 'VHS Liquidating Trust v. MultiPlan Corp.', 'Case revived',
  'In California, an algorithm that sets what insurers pay hospitals can be price fixing',
  'MultiPlan’s algorithm uses claims from more than 700 insurers to suggest what each should pay a hospital outside its network. A trust for a bankrupt hospital group says that insurers followed it almost every time and that payments fell for everyone. A trial judge had ended the case, saying that there was no price to fix.',
  'The appeals court disagreed. What an insurer pays a hospital can be a price, so the law on competition can apply. The case went back to the trial judge.',
  'California trial courts.',
  'Nobody has been found to have broken the law. MultiPlan’s other arguments have not been decided. In November 2026, California’s highest court was asked to review the ruling.',
  'Does a shared tool tell you and your competitors what to pay suppliers?',
  CITES['VHS Liquidating Trust v. MultiPlan Corp.'], []),
R('california-getty-watermarks', '2026-04-23', 'federal', 'CA', 'owner', 'U.S. District Court, Northern District of California', 'Getty Images (US), Inc. v. Stability AI, Ltd.', 'Goes ahead in part',
  'AI pictures with a broken Getty watermark may mislead buyers',
  'Getty Images sells photographs. It says that Stability AI’s picture generator learned from images on the internet, and that some of its pictures come out with a distorted Getty watermark.',
  'The judge kept the claims about Getty’s name and brand, because people who see the mark may think that Getty is behind the picture. One claim, about false copyright information, was dismissed for now. Getty had not shown that Stability AI meant to hide copying.',
  'This is an early decision, and nobody has won. Getty was given two weeks to try again on the claim it lost. By May 21, 2026 it had not done so, according to Stability AI.',
  'Do pictures your company makes with AI ever show something that looks like another company’s logo?', []),
R('california-minimax-studios', '2026-05-22', 'federal', 'CA', 'owner', 'U.S. District Court, Central District of California', 'Disney Enterprises, Inc. v. MiniMax', 'Goes ahead',
  'Hollywood studios may sue a Chinese AI video maker in California',
  'Disney, Universal and Warner Bros. say that the video app Hailuo AI learned from their films and invites users to make clips with their characters. It was advertised as a “Hollywood studio in your pocket.” One company behind it is based in Shanghai, another in Singapore.',
  'The judge refused to dismiss the case. The studios had described both direct copying and encouraging others to copy. The Shanghai company’s own trademark papers suggested that it did business in the United States.',
  'The Shanghai company may still show that it had no part in the American business. The judge did not decide if training done abroad falls under U.S. copyright law.',
  'If you buy an AI video tool from abroad, who answers for it in an American court?', []),
]
CITE.update({'california-getty-watermarks': 'Getty Images (US), Inc. v. Stability AI, Ltd., Case No. 3:25-cv-06891, Docket No. 53, United States District Court for the Northern District of California, April 23, 2026', 'california-minimax-studios': 'Disney Enterprises, Inc. v. MiniMax, Case No. 2:25-cv-08768, Docket No. 57, United States District Court for the Central District of California, May 22, 2026', 'north-carolina-realpage': CITES['United States v. RealPage, Inc.'], 'dc-google-remedies': CITES['United States v. Google LLC (remedies)'], 'new-york-adelphi-student': CITES['Matter of Newby v. Adelphi University']})
LEVELS = {'us': 'U.S. Supreme Court', 'appeals': 'Federal appeals court', 'high': 'State’s highest court', 'sapp': 'State appeals court', 'trial': 'Trial-level court', 'rule': 'Court rule'}
for e in ENTRIES:
    ct = e.setdefault('ct', 'rule' if e['kind'] == 'rule' else 'appeals' if e.get('appeals') else 'trial')
    if ct == 'appeals':
        small = e['slug'] in ('fourth-circuit-nwaubani', 'first-circuit-molina-diaz', 'sixth-circuit-woodruff')
        e['weight'] = 'notable' if small else 'binds'
        where = CNAME[e['circ']] + ' Circuit'
        e['binds'] = ('Only the people in this case. It shows how the ' + where + ' sees the question, but it does not set a rule.') if small else \
            'All federal trial courts in the country when they decide patent cases.' if e['circ'] == 'FC' else \
            f'The federal trial courts in the {where}. Courts in other circuits may follow it, but do not have to.'
    elif ct == 'trial':
        e['weight'], e['binds'] = 'notable', 'Only the people in this case. Other judges may find it useful, but do not have to follow it.'
WEIGHT = {'binds': 'Binds other courts', 'notable': 'Notable, not binding'}
ENTRIES.sort(key=lambda e: e['date'] + ('-00' if len(e['date']) == 7 else ''), reverse=True)
assert len({e['slug'] for e in ENTRIES}) == len(ENTRIES)
assert all(e['slug'] in CITE for e in ENTRIES if e['kind'] == 'ruling')
ENTRIES = [e for e in ENTRIES if e['slug'] not in LATER]
for e in ENTRIES:
    e['areas'] = [k for k, v in AREAS.items() if e['slug'] in v[2].split()] + (['rules'] if e['kind'] == 'rule' else [])
assert all(e['areas'] for e in ENTRIES), [e['slug'] for e in ENTRIES if not e['areas']]
assert {x for v in AREAS.values() for x in v[2].split()} <= {e['slug'] for e in ENTRIES}
SHORT = []  # short entries: shown in the list, no page of their own
for day_, where, ct, topic, ar, case, result, head, text, cite in S:
    kind_, _, code = where.partition(':')
    e = dict(short=True, kind='ruling', date=day_, ct=ct, topic=topic, areas=[ar], case=case, result=result, head=head, text=text, cite=cite, level='state' if kind_ == 's' else 'federal', states=[code] if kind_ == 's' else [] if where in ('x', 'us') or kind_ == 'c' else [where])
    if kind_ == 'c':
        e.update(circ=code, states=CIRC[code], appeals=True)
    if where == 'us':  # U.S. Supreme Court
        e['circ'] = 'US'
    assert (ct == 'us') == (where == 'us'), case
    assert topic in TOPICS and ar in AREAS and ct in LEVELS and all(x in NAMES for x in e['states']), case
    # what binds: a reported federal appeals decision, or a state's highest court. State appeals decisions are left without a label.
    if ct in ('high', 'us') or ct == 'appeals' and re.search(r'F\.(3|4)(d|th)', cite):
        e['weight'] = 'binds'
    elif ct in ('trial', 'appeals') or 'unpublished' in cite or 'nonprecedential' in cite:
        e['weight'] = 'notable'
    SHORT.append(e)
assert len({e['cite'] for e in SHORT}) == len(SHORT)
for e in ENTRIES + SHORT:
    e['pub'] = PUBLIC.get(e.get('cite') or CITE.get(e.get('slug')), '')
unknown = set(PUBLIC) - {e.get('cite') or CITE.get(e.get('slug')) for e in ENTRIES + SHORT}
assert not unknown, unknown
LIVE = len(sys.argv) > 1 and sys.argv[1] == 'live'
if LIVE:  # the live site shows a ruling only when its public copy is confirmed in public_sources.py
    ENTRIES = [e for e in ENTRIES if e['pub'] or e['kind'] == 'rule']
    SHORT = [e for e in SHORT if e['pub']]
ALL = sorted(ENTRIES + SHORT, key=lambda e: e['date'] + ('-00' if len(e['date']) == 7 else ''), reverse=True)
DCBIG = 'M901.4,434.9L925.7,410.0L938.5,422.1L968.6,452.0L926.9,494.0L925.7,474.1L926.9,460.9L901.4,434.9Z'  # Washington, D.C., enlarged, drawn in a circle at (935, 452)
SMALL = ['VT', 'NH', 'MA', 'RI', 'CT', 'NJ', 'DE', 'MD', 'DC']
OFF = {'FL': (14, 2), 'LA': (-8, 2), 'MI': (10, 18), 'ID': (0, 18), 'CA': (-6, 0), 'KY': (6, 3), 'VA': (8, 4), 'WV': (-4, 6), 'NY': (6, -2), 'OK': (14, 0), 'MN': (-6, 0), 'IL': (0, -6), 'AK': (8, -8)}
PILL = {'1': (1005, 105), '2': (938, 222), '3': (915, 266), '4': (908, 345), '5': (436, 520), '6': (712, 298), '7': (640, 322), '8': (500, 205), '9': (150, 204), '10': (322, 352), '11': (703, 476)}
TINT = {'1': 'c', '2': 'a', '3': 'd', '4': 'c', '5': 'd', '6': 'b', '7': 'a', '8': 'c', '9': 'a', '10': 'b', '11': 'a', 'DC': 'b'}
TERR = {'HI': (0, 'Hawaii'), 'GU': (212, 'Guam'), 'MP': (424, 'N. Mariana Islands'), 'PR': (636, 'Puerto Rico'), 'VI': (848, 'U.S. Virgin Islands')}  # shown in boxes
OF = {a: c for c, st in CIRC.items() for a in st}  # state or territory: its circuit


def readlink(e):
    if not e['pub']:
        return '' if e['kind'] == 'rule' else '<p class="srcs hint">Staging note: public copy not confirmed yet. This entry stays off the live site until it is.</p>'
    return f'<p class="srcs"><a class="read" href="{e["pub"]}" rel="noopener">Read the ruling (PDF)</a></p>'


def circuit(e):
    return e.get('circ') or (OF[e['states'][0]] if e['level'] == 'federal' and e['states'] else '')


def cname(c):
    if c == 'FC':
        return 'National patent appeals court'
    return CNAME[c] + ('' if c == 'US' else ' Circuit')


def area(c):
    if c == 'US':
        return 'the whole country'
    if c not in CIRC:
        return 'certain subjects, such as patents, for the whole country'
    n = [('the ' if a in ('DC', 'VI', 'MP') else '') + NAMES[a] for a in CIRC[c]]
    return ', '.join(n[:-1]) + ' and ' + n[-1] if len(n) > 1 else n[0]


def about(c):
    """One or two plain sentences for the panel beside the map."""
    if c == 'US':
        return 'The highest court in the country. Its decisions bind every federal court, and every state court on questions of federal law.'
    if c == 'DC':
        return 'The federal appeals court for one city, Washington, D.C. It is lit up in the circle on the map. Government agencies sit there, so this court decides many cases against them, such as a case against the Copyright Office.'
    if c == 'FC':
        return 'One court for patent appeals from every state, and a few other kinds of cases. If a company in Texas loses a patent case, its appeal goes here, not to the Fifth Circuit. Lawyers call this court the Federal Circuit.'
    return 'Covers ' + area(c) + '.'


def order(c):
    return f'{c}{"th" if c not in "123" else ["st", "nd", "rd"][int(c) - 1]}'


def svg():
    o = '<svg id="map" viewBox="0 0 1050 735" role="group" aria-label="Map of the United States and its territories. Choose a state to see its entries.">'
    def at(a):
        return f'class="p t-{TINT[OF[a]]}" data-st="{a}" data-c="{OF[a]}"'
    for a, (x, label) in TERR.items():
        o += f'<g {at(a)}><title></title><rect class="box" x="{x}" y="628" width="200" height="100" rx="8"/><path class="st" d="{GEO["shape"][a]}"/><text class="tn" x="{x + 100}" y="653">{label}</text></g>'
    for a in NAMES:
        if a not in TERR:
            o += f'<path {at(a).replace("p t-", "p st t-")} d="{GEO["shape"][a]}"><title></title></path>'
    o += '<g class="outer">' + ''.join(f'<path data-o="{c}" d="{d}"/>' for c, d in GEO['outline'].items()) + '</g>'
    for a in NAMES:
        if a not in SMALL and a not in TERR:
            (x, y), (dx, dy) = GEO['label'][a], OFF.get(a, (0, 0))
            o += f'<text class="ab" data-st="{a}" data-c="{OF[a]}" x="{x + dx}" y="{y + dy + 5}">{a}</text>'
    for i, a in enumerate(SMALL):
        y = 200 + i * 34
        o += f'<g {at(a)}><title></title><rect class="st" x="988" y="{y}" width="56" height="29" rx="5"/><text x="1016" y="{y + 20}">{a}</text></g>'
    for c, (x, y) in PILL.items():
        o += f'<g class="pill" data-c="{c}"><title></title><rect x="{x - 29}" y="{y - 17}" width="58" height="34" rx="17"/><text x="{x}" y="{y + 7}">{order(c)}</text></g>'
    o += f'<g {at("DC").replace("class=\"p", "id=\"dc\" class=\"p")}><title></title><path class="lead" d="M829,269L890,400"/><circle class="dot" cx="828" cy="267" r="5"/><g transform="translate(-18 0)"><circle class="lens" cx="935" cy="452" r="60"/><path class="st" d="{DCBIG}"/><text class="tn" x="935" y="541">Washington, D.C.</text><text class="sm" x="935" y="562">enlarged</text></g></g>'
    o += '<g id="banner"><rect x="110" y="200" width="800" height="150" rx="16"/><text x="510" y="262"></text><text x="510" y="316"></text></g>'
    return o + '</svg>'


def views(e):
    return [k for k, v in VIEWS.items() if e['topic'] in v[3].split()]


def smallmap(k=''):
    """Still map for the section pages and the home page. Shaded: a court that sits there has a ruling or rule in our list."""
    on = {a for e in ALL if not e.get('appeals') and (not k or k in views(e)) for a in e['states']}
    o = '<svg class="loc shade" viewBox="0 0 1050 735" aria-hidden="true">'
    for a, d in GEO['rough'].items():
        o += f'<path class="{"some" if a in on else "off"}" d="{d}"/>'
    return o + '</svg>'


def section(k):
    """The rulings block on a section page: a small map and four rulings, each with a question for the company."""
    by = {e['slug']: e for e in ENTRIES}
    name, _, text, _, picks = VIEWS[k]
    li = ''.join(f'<li><a href="ruling-{s}.html">{by[s]["head"]}</a><span>{by[s]["case"].rstrip(".")}. {LEVELS[by[s]["ct"]]}, {day(by[s])}. {by[s]["result"]}.</span><span class="q">{by[s]["ask"]}</span></li>' for s in picks.split())
    return f'''<!--hold--><section class="band rulings"><div class="wrap split"><div><h2>What courts have said</h2><p>{text}</p><a class="maplink" href="ai-rulings.html#for-{k}" aria-label="Open the map of AI rulings for {name.lower()}">{smallmap(k)}</a><p class="hint">Shaded: a court there has a ruling or rule in our list.</p><p><a class="btn quiet" href="ai-rulings.html#for-{k}">Open these on the map</a></p></div><div><ul class="picks">{li}</ul><p class="hint">General information, not legal advice. Some of these cases continue, and decisions can be changed. <a href="disclaimer.html">Read the disclaimer</a>.</p></div></div></section><!--/hold-->'''


def locator(e):
    """Small still map on a ruling's page: where the court sits."""
    c = circuit(e)
    on = set(NAMES) if c in ('FC', 'US') else set(CIRC[c]) if c else set(e['states'])
    own = set(e['states']) if c and not e.get('appeals') else set()
    what = 'the whole country' if c in ('FC', 'US') else cname(c) if c else ', '.join(NAMES[a] for a in e['states'])
    if own:
        what += ', with ' + ', '.join(NAMES[a] for a in e['states']) + ' darker'
    o = f'<svg class="loc" viewBox="0 0 1050 735" role="img" aria-label="Map: {what} highlighted">'
    for a, d in GEO['rough'].items():
        if a not in TERR or a in on:
            o += f'<path class="{"own" if a in own else "on" if a in on else "off"}" d="{d}"/>'
            if a in TERR:
                o += f'<text x="{TERR[a][0] + 100}" y="652">{TERR[a][1]}</text>'
    if on == {'DC'}:
        o += f'<circle class="ring" cx="{GEO["label"]["DC"][0]}" cy="{GEO["label"]["DC"][1]}" r="16"/>'
    return o + f'</svg><p class="hint loccap">{"Highlighted: " + what + "."}</p>'


def spot(e):
    """Link back to the map with this court's place selected."""
    return 'ai-rulings.html#' + ('circuit-' + circuit(e) if e['level'] == 'federal' else 'state-' + e['states'][0])


def place(e):
    if e['ct'] == 'us':
        return ''
    st = '' if e.get('appeals') else '<span>' + ", ".join(NAMES[s] for s in e["states"]) + '</span>'
    return (f'<span>{cname(circuit(e))}</span>' if e['level'] == 'federal' else '') + st


def day(e):
    if len(e['date']) == 7:
        return date.fromisoformat(e['date'] + '-01').strftime('%B %Y')
    d = date.fromisoformat(e['date'])
    return f'{d:%B} {d.day}, {d.year}'


def tag(e):
    name = 'Highest court in D.C.' if e['ct'] == 'high' and e['states'] == ['DC'] else LEVELS[e['ct']]
    if e['ct'] in ('trial', 'rule'):
        name = ('Federal ' if e['level'] == 'federal' else 'State ') + ('trial-level court' if e['ct'] == 'trial' else 'court rule')
    return f'<span class="tag c-{e["ct"]}">{name}</span>'


def weight(e):
    return f'<span class="w-{e["weight"]}">{WEIGHT[e["weight"]]}</span>' if 'weight' in e else ''


def kinds(e):
    """Area of law, then the AI question, without saying the same word twice."""
    return '. '.join(dict.fromkeys([AREAS[a][0] for a in e['areas']] + [TOPICS[e['topic']][0]]))


def card(e):
    if e.get('short'):
        whole = '' if e['states'] else '<span>Whole country</span>'
        return (f'<li class="entry short" data-level="{e["level"]}" data-topic="{e["topic"]}" data-areas="{" ".join(e["areas"])}" data-states="{" ".join(e["states"])}" data-circuit="{circuit(e)}" data-court="{e["ct"]}"><details><summary>'
                f'<span class="meta">{tag(e)}{whole or place(e)}<span>{day(e)}</span></span><h3>{e["head"]}</h3>'
                f'<span class="sub"><strong>{e["result"]}.</strong> {kinds(e)}.</span></summary><p>{e["text"]}</p><p class="cite">{e["cite"]}.</p>{readlink(e)}{f'<p class="wt">{weight(e)}</p>' if "weight" in e else ""}</details></li>')
    return (f'<li class="entry" data-level="{e["level"]}" data-topic="{e["topic"]}" data-areas="{" ".join(e["areas"])}" data-states="{" ".join(e["states"])}" data-circuit="{circuit(e)}" data-court="{e["ct"]}"><a href="ruling-{e["slug"]}.html">'
            f'<p class="meta">{tag(e)}{place(e)}<span>{day(e)}</span></p><h3>{e["head"]}</h3>'
            f'<p class="sub"><strong>{e["result"]}.</strong> {kinds(e)}. {e["case"].rstrip(".")}.</p>{f'<p class="wt">{weight(e)}</p>' if "weight" in e else ""}</a></li>')


def biggest():
    by = {e['slug']: e for e in ENTRIES}
    def li(slug, why):
        e = by[slug]
        return f'<li><a href="ruling-{slug}.html">{e["head"]}</a><span>{e["case"].rstrip(".")}. {LEVELS[e["ct"]]}. {why}</span></li>'
    return f'''<section class="band" id="biggest"><div class="wrap"><h2>The decisions that matter most so far</h2><p class="lede">The U.S. Supreme Court has not yet decided a case that is squarely about AI. These are the closest, and the strongest from the courts below it.</p>
<div class="big"><div><h3>Many courts must follow these</h3><ul>
{li('supreme-court-cox', 'Not about AI, but it limits when a company answers for what its users copy. The whole country.')}
{li('third-circuit-ross', 'Federal courts in Pennsylvania, New Jersey, Delaware and the U.S. Virgin Islands.')}
{li('dc-circuit-thaler', 'Federal courts in Washington, D.C. The Copyright Office follows the same rule.')}
{li('new-jersey-facial-recognition', 'All New Jersey state courts.')}
{li('ninth-circuit-amazon-perplexity', 'Federal courts in nine western states, on AI assistants that visit other companies’ websites.')}
{li('wisconsin-loomis', 'All Wisconsin state courts, on risk scores in sentencing.')}
{li('ninth-circuit-facebook-faces', 'Federal courts in nine western states, on face data.')}
{li('third-circuit-hotel-prices', 'Federal courts in Pennsylvania, New Jersey, Delaware and the U.S. Virgin Islands, on shared pricing software.')}
{li('arizona-ai-victim-video', 'Arizona trial courts, unless the state’s supreme court changes it.')}</ul></div>
<div><h3>The Supreme Court said no</h3><p>When the Court declines a case, the decision below stands. It does not mean that the Court agrees.</p><ul>
<li><a href="ruling-dc-circuit-thaler.html">Can a machine be the author of a picture?</a><span>Thaler v. Perlmutter, No. 25-449. Declined March 2, 2026.</span></li></ul></div>
<div><h3>Watch these next</h3><ul>
<li><a href="ruling-third-circuit-ross.html">May AI be trained on a competitor’s protected text?</a><span>ROSS has said that it will ask the U.S. Supreme Court. We found no request filed as of {UPDATED}.</span></li>
<li><a href="ruling-arizona-ai-victim-video.html">May an AI version of a victim speak in court?</a><span>The state has asked the Arizona Supreme Court to take the case. We found no answer as of December 14, 2026.</span></li></ul></div></div></div></section>'''


def index():
    topics = ''.join(f'<option value="{k}">{v[0]}</option>' for k, v in TOPICS.items())
    opts = ''.join(f'<option value="{a}">{n}</option>' for a, n in sorted(NAMES.items(), key=lambda x: x[1]))
    lv = ''.join(f'<option value="{k}" data-level="{"federal" if k in ("us", "appeals") else "state" if k in ("high", "sapp") else ""}">{v}</option>' for k, v in LEVELS.items())
    def btn(c, label):
        return f'<button type="button" class="t-{TINT.get(c, "n")}" data-c="{c}" data-name="{cname(c)}" data-about="{about(c)}" aria-pressed="false">{label}</button>'
    places = ''.join(btn(c, order(c) if c.isdigit() else 'D.C.') for c in CNAME if c in CIRC)
    whole = btn('US', 'U.S. Supreme Court')
    areas = ''.join(f'<option value="{k}">{v[0]}</option>' for k, v in AREAS.items())
    vs = ''.join(f'<button type="button" data-v="{k}" data-topics="{v[3]}" data-about="{v[2]}" aria-pressed="false">{v[0]}</button>' for k, v in VIEWS.items())
    return f'''<section class="band maphead"><div class="wrap"><h1>AI in U.S. courts: where the rulings stand</h1>
<p class="lede">Choose your state to see what its courts, and the federal courts above it, have said about AI. In plain English, for people who run companies.</p>
<p class="notice"><strong>General information, not legal advice.</strong> This is a selection, not a complete record. We prepare the summaries with the help of AI tools, and they can contain mistakes. Read the decision itself and ask a lawyer before you rely on it. <a href="disclaimer.html">Full disclaimer</a>. Last updated {UPDATED}.</p></div></section>
<section class="band white mapband" id="rulings"><div class="wrap">
<div class="views" id="views" role="group" aria-labelledby="viewhead" hidden><p id="viewhead">Show rulings for</p><button type="button" data-v="" data-topics="" data-about="Every ruling and rule in our list." aria-pressed="true">Everyone</button>{vs}<p class="hint" id="viewtext" role="status"></p></div>
<div class="controls" hidden><div class="seg" role="group" aria-label="Courts"><button type="button" data-level="federal" aria-pressed="true">Federal courts, by circuit</button><button type="button" data-level="state" aria-pressed="false">State courts, by state</button></div>
<label class="pick">Find your state <select id="state"><option value="">Choose a state or territory</option>{opts}</select></label></div>
<div class="circs" id="circs"><div class="crow" role="group" aria-labelledby="crow1"><p id="crow1">12 circuits, each a region of the country</p>{places}</div>
<div class="crow wide" role="group" aria-labelledby="crow2"><p id="crow2">Above all circuits</p>{whole}</div></div>
<div class="maprow"><div class="sel" id="sel" role="status"><p class="seltitle" id="seltitle"></p><p id="seltext"></p><p class="selgo"><button type="button" class="linkish" id="other" hidden></button><button type="button" class="linkish" id="clear" hidden>Clear selection</button><a class="linkish godown" href="#list" id="godown" hidden></a></p></div>
<div class="mapbox v-federal" id="mapbox">{svg()}<p class="hint" id="maphint"></p></div>
<div class="listbox" id="list"><div class="filters"><label>AI question <select id="topic"><option value="">All questions</option>{topics}</select></label><label>Area of law <select id="area"><option value="">All areas</option>{areas}</select></label><label>Court level <select id="court"><option value="">All levels</option>{lv}</select></label><label>Search <input id="find" type="search" placeholder="A company or a word" autocomplete="off"></label></div><p id="count" class="count" role="status"></p><ul class="entries">{''.join(card(e) for e in ALL)}</ul></div></div></div></section>
{biggest()}
<section class="band"><div class="wrap split"><div><h2>Who is above whom?</h2></div><div><p>The United States has two court systems, federal and state. In each one, a higher court’s published decision must be followed by the courts below it.</p>
<table class="ladder"><thead><tr><th>Level</th><th>Federal courts</th><th>State courts</th></tr></thead><tbody>
<tr><th>Top</th><td colspan="2"><strong>U.S. Supreme Court.</strong> Binds every court in the country on federal law.</td></tr>
<tr><th>High</th><td><strong>Federal appeals courts.</strong> There are 12 regions, called circuits. Each court binds the federal trial courts in its region.</td><td><strong>The state’s highest court</strong>, usually called its supreme court. It binds all courts of that state.</td></tr>
<tr><th>Middle</th><td>None</td><td><strong>State appeals courts.</strong> They bind trial courts in the state, or in part of it. Some small states have none.</td></tr>
<tr><th>First</th><td><strong>Trial-level courts.</strong> They decide one case. Nobody else has to follow.</td><td><strong>Trial courts.</strong> The same. In New York, confusingly, the trial court is called the “Supreme Court.”</td></tr></tbody></table>
<h3>Why Washington, D.C. has its own circuit</h3><p><strong>The D.C. Circuit</strong> is the federal appeals court for one city, Washington, D.C. It hears many cases against federal agencies, such as the Copyright Office. Washington also has its own local courts, and the highest of them is called the D.C. Court of Appeals. You will find it under state courts.</p></div></div></section>
<section class="band white"><div class="wrap split"><div><h2>How we choose and check</h2></div><div><p>We list decisions and rules that matter to a company using AI. This is a selection, not a complete record. Missing a ruling here does not mean that none exists. The rulings that matter most have their own page. Others open in the list with a short summary. Patent cases are not included yet. Many individual judges have their own requirements that are not listed.</p><p>We find and summarize rulings with the help of AI tools. We then compare the main facts with the court’s own text, or with passages taken from it. We have not read every opinion from the first page to the last.</p><p>The area of law says what kind of case it was, for example a divorce or a criminal trial. The AI question says what the court decided about AI.</p><p>Each ruling carries its full citation and a link to a free public copy of the decision, so that you or your lawyer can read it. Each rule links to the court’s document or to a published summary. Always check the court’s current text, and ask your lawyer what it means for you.</p><p>Is something missing, wrong or out of date? <a href="contact.html">Tell us</a>. We check it against the court’s document and correct the page.</p></div></div></section>
<!--hold--><section class="cta"><div class="wrap"><h2>One ruling, four readers</h2><p>Our newsletter takes one AI ruling at a time and asks what it means for business, for science and IP, for the board and for the lawyer.</p><p class="buttons"><a class="btn" href="newsletter.html">See the newsletter</a><a class="btn quiet" href="checklist.html">Try the ten questions</a></p></div></section><!--/hold-->'''


def detail(e, share):
    srcs = ' '.join(f'<a href="{u}" rel="noopener">{l}</a>' for l, u in e['src'] if not (e['pub'] and l in ('Read the opinion', 'Read the order')))
    who = f'<h2>Who must follow it</h2><p>{weight(e)} {e["binds"]}</p>' if 'weight' in e else ''
    more = [x for x in ENTRIES if x is not e and x['topic'] == e['topic'] and x['kind'] == e['kind']][:3]
    more_title = 'More on this AI question' if more else 'Newest rulings'
    more = more or [x for x in ENTRIES if x is not e and x['kind'] == 'ruling'][:3]
    return f'''<article class="wrap prose page-top ruling"><p class="back"><a href="{spot(e)}">Back to the map</a></p><p class="meta">{tag(e)}{place(e)}<span>{day(e)}</span></p>
<h1>{e["head"]}</h1><dl class="facts"><div><dt>{"Case" if e["kind"] == "ruling" else "Rule"}</dt><dd>{e["case"]}</dd></div><div><dt>Court</dt><dd>{e["court"]}</dd></div>{f'<div><dt>Level</dt><dd>The highest court in the country</dd></div>' if e["ct"] == "us" else '<div><dt>Covers</dt><dd>Patents and a few other subjects, for the whole country</dd></div>' if circuit(e) == 'FC' else f'<div><dt>Circuit</dt><dd>{cname(circuit(e))} ({area(circuit(e))})</dd></div>' if e["level"] == "federal" else ""}<div><dt>Area of law</dt><dd>{", ".join(f'<a href="ai-rulings.html#area-{a}">{AREAS[a][0]}</a>' for a in e["areas"])}</dd></div><div><dt>Useful for</dt><dd>{", ".join(f'<a href="ai-rulings.html#for-{k}">{VIEWS[k][0]}</a>' for k in views(e))}</dd></div><div><dt>Result</dt><dd>{e["result"]}</dd></div></dl>{locator(e)}
<h2>{"What happened" if e["kind"] == "ruling" else "Background"}</h2><p>{e["what"]}</p><h2>{("What the judge decided" if e["ct"] == "trial" else "What the court decided") if e["kind"] == "ruling" else "What it says"}</h2><p>{e["decided"]}</p>{who}<h2>What to keep in mind</h2><p>{e["open"]}</p>
<div class="askbox"><h2>A question for your company</h2><p>{e["ask"]}</p><p><a href="checklist.html">Try the ten questions about your company’s AI</a></p></div>
<h2>Source</h2>{f'<p>{CITE[e["slug"]]}.</p>' if e["slug"] in CITE else ""}{readlink(e)}{f'<p class="srcs">{srcs}</p>' if srcs else ""}<p class="notice"><strong>General information, not legal advice.</strong> Botformed is not a law firm. We prepared this summary with the help of AI tools, and it can contain mistakes. Courts change their rules, and decisions can be changed or reversed after the date below. Read the decision itself and ask a lawyer before you rely on it. <a href="disclaimer.html">Full disclaimer</a>. <a href="contact.html">Report a mistake</a>. Checked {UPDATED}.</p>{share}
<h2>{more_title}</h2><ul class="entries">{''.join(card(x) for x in more)}</ul></article>'''


def add(pages, share):
    share = share.replace('this guide', 'this page')
    pages['ai-rulings'] = dict(hold=True, title='AI in U.S. courts: map of rulings', desc='A plain-English map of federal and state rulings and rules on AI chats, confidential files, experts, court filings and copyright, by circuit, state and area of law.', body=index())
    for e in ENTRIES:
        pages['ruling-' + e['slug']] = dict(hold=True, title=e['head'], desc=f'{e["court"]}, {day(e)}. {e["result"]}. Explained in plain English.', body=detail(e, share))
