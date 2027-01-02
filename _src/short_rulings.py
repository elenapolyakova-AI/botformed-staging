"""Short entries for the AI rulings map: no page of their own. Each was checked against the opinion before it was added.
S(date, where, court level, topic, area, case, result, head, text, full citation)
where = state, for a federal trial court too; c:9 = federal appeals court of that circuit; s:WI = state court."""
S = []
def s(*a):
    S.append(a)

s('2025-09-11', 'CA', 'trial', 'owner', 'copyright', 'In re Google Generative AI Copyright Litigation', 'Goes ahead in part',
  'Claims over six Google AI models go forward, ten are out',
  'Artists and authors say that Google trained its AI on their works. The judge kept the claims on six models, including Gemini and Imagen. For ten others the complaint gave no facts. Whether the training was fair use comes later.',
  'In re Google Generative AI Copyright Litigation, Case No. 5:23-cv-03440, 809 F. Supp. 3d 903, United States District Court for the Northern District of California, September 11, 2025')
s('2026-08-20', 'CA', 'trial', 'owner', 'copyright', 'Tanzer v. Adobe Inc.', 'Dismissed in part, may try again',
  'An author could not yet show that Adobe used her books',
  'A writer said that an AI model Adobe worked on with NVIDIA had learned from pirated copies of her books. The judge found too few facts to support that part of her case and let her rewrite it.',
  'Tanzer v. Adobe Inc., Case No. 3:26-cv-04712, United States District Court for the Northern District of California, August 20, 2026')
s('2024-02-12', 'CA', 'trial', 'owner', 'copyright', 'Tremblay v. OpenAI, Inc.', 'Mostly dismissed, may try again',
  'An early case against ChatGPT lost most of its side claims',
  'Four authors, among them Sarah Silverman, sued OpenAI over training on their books. They had not shown any ChatGPT answer that closely copied a book, so that claim was dismissed, with leave to try again. A claim of unfair business practice stayed.',
  'Tremblay v. OpenAI, Inc., Case No. 3:23-cv-03223, 716 F. Supp. 3d 772, United States District Court for the Northern District of California, February 12, 2024')
s('2025-10-27', 'NY', 'trial', 'owner', 'copyright', 'In re OpenAI, Inc. Copyright Infringement Litigation (authors)', 'Goes ahead',
  'Detailed ChatGPT outlines of a novel may copy the novel',
  'Authors showed summaries and sequel ideas that ChatGPT wrote with their characters and plots. The judge said that a jury could find some of them too close to the books. Fair use is not decided.',
  'In re OpenAI, Inc. Copyright Infringement Litigation, Case No. 1:24-cv-00084, United States District Court for the Southern District of New York, October 27, 2025')
s('2025-07-17', 'CA', 'trial', 'owner', 'copyright', 'Bartz v. Anthropic PBC (class action)', 'Class action allowed',
  'Authors could sue Anthropic together over pirated books',
  'The judge let owners of books downloaded from two pirate libraries join in one class action. He refused the same for a third collection and for books that Anthropic had scanned.',
  'Bartz v. Anthropic PBC, Case No. 3:24-cv-05417, 791 F. Supp. 3d 1038, United States District Court for the Northern District of California, July 17, 2025')
s('2016-07-13', 's:WI', 'high', 'justice', 'criminal', 'State v. Loomis', 'Allowed, with limits',
  'A judge may look at a secret risk score, but may not rest a sentence on it',
  'A man said that it was unfair to sentence him with the help of COMPAS, a program whose method is a trade secret. Wisconsin’s highest court allowed it with warnings: the score may not decide prison or its length, and the judge must give other reasons.',
  'State v. Loomis, No. 2015AP157-CR, 2016 WI 68, 881 N.W.2d 749, Supreme Court of Wisconsin, July 13, 2016')
s('2021-02-03', 's:NJ', 'sapp', 'justice', 'criminal', 'State v. Pickett', 'Code must be shown',
  'The defense may inspect the code behind DNA software',
  'A program called TrueAllele linked a man to a shooting from mixed DNA. The court ordered access to its source code, under confidentiality, so that his side could test it. Whether the program is reliable was left open.',
  'State v. Pickett, No. A-4207-19T4, 246 A.3d 279, New Jersey Superior Court, Appellate Division, February 3, 2021')
s('2022-06-14', 'NM', 'trial', 'justice', 'criminal', 'United States v. Vallo', 'Evidence thrown out',
  'One alert from a gunshot detector was not enough to stop a man',
  'Software called ShotSpotter listened for gunfire and marked a circle on a map. Police stopped a man because he stood inside it. The judge wanted something more than one alert, and threw out the gun and what he said afterwards.',
  'United States v. Vallo, Case No. 1:20-cr-02059, 608 F. Supp. 3d 1071, United States District Court for the District of New Mexico, June 14, 2022')
s('2024-05-09', 's:DC', 'high', 'justice', 'criminal', 'Mitchell v. United States', 'Convictions undone',
  'A gunshot alert can help the police, but not on its own',
  'Officers stopped a man after a ShotSpotter alert on their phones. Washington’s highest local court said that such an alert may be one reason among others. Here the reasons together were too weak, so his convictions were undone and the case went back.',
  'Mitchell v. United States, No. 20-CF-0073, 314 A.3d 1144, District of Columbia Court of Appeals, May 9, 2024')
s('2023-06-07', 's:NJ', 'sapp', 'justice', 'criminal', 'State v. Arteaga', 'Details must be shown',
  'After a face match, the defense may ask how the software works',
  'New York police used face recognition to help identify a robbery suspect. The New Jersey appeals court ordered the state to hand over the remaining details that his side had asked for about the technology. In 2026 the state’s highest court ruled on the same subject in State v. Miles, which is also on this map.',
  'State v. Arteaga, No. A-3078-21, 296 A.3d 542, New Jersey Superior Court, Appellate Division, June 7, 2023')
s('2026-03-26', 'c:3', 'appeals', 'justice', 'criminal', 'United States v. Anderson', 'Software accepted',
  'A federal appeals court accepts DNA matching by software',
  'TrueAllele linked a man to a gun with odds in the trillions. He said that the method was not reliable. The court found it “reliable enough” for a federal trial, where its weak points can be questioned.',
  'United States v. Anderson, No. 25-1223, 171 F.4th 232, United States Court of Appeals for the Third Circuit, March 26, 2026')
s('2025-03-19', 's:NY', 'trial', 'justice', 'criminal', 'People v. Shah', 'Request refused',
  'A New York judge treated a face match as a lead, not as proof',
  'A man accused of an assault on a bus wanted details of the federal software that had matched his face. The judge said that the match was only a tool of the investigation: the victim then picked his photo from a group. The details were also in federal hands. The case was not dismissed.',
  'People v. Shah, Docket No. CR-046935-24KN, 2025 NY Slip Op 50350(U), Criminal Court of the City of New York, Kings County, March 19, 2025 (unpublished)')
s('2026-09-09', 'NY', 'trial', 'claims', 'business', 'Hoare v. Oddity Tech Ltd.', 'Dismissed',
  'Praising your AI is not fraud if you never said it brought the sales',
  'Investors said that a beauty company had exaggerated how much AI drove its growth. The judge found no statement that sales came mainly from technology, and the company had also described its ordinary marketing.',
  'Hoare v. Oddity Tech Ltd., Case No. 1:24-cv-06571, United States District Court for the Southern District of New York, September 9, 2026')
s('2025-01-27', 'NY', 'trial', 'claims', 'business', 'In re GigaCloud Technology Inc. Securities Litigation', 'Goes ahead in part',
  'Saying you use AI when staff say you do not can go to court',
  'GigaCloud told investors that AI ran its logistics. Former employees said that they never saw it. The judge let the claims about AI go forward and dismissed the rest.',
  'In re GigaCloud Technology Inc. Securities Litigation, Case No. 1:23-cv-10645, 2025 WL 307378, United States District Court for the Southern District of New York, January 27, 2025')
s('2026-06-23', 'NY', 'trial', 'claims', 'business', 'Securities and Exchange Commission v. Mantinan', 'On hold',
  'The “AI shopping app” case waits for the criminal trial',
  'The government says that the founder of the app Nate told investors that AI completed purchases, while people did much of the work. He also faces criminal charges, so the civil case is paused. Nothing has been decided about the accusations.',
  'Securities and Exchange Commission v. Mantinan, Case No. 1:25-cv-02937, United States District Court for the Southern District of New York, June 23, 2026')
s('2020-12-22', 'MI', 'trial', 'decide', 'public', 'Cahoo v. Fast Enterprises LLC', 'No class action',
  'People accused of fraud by a computer could not sue as one group',
  'Michigan’s automated system marked people as cheats on unemployment benefits. Five of them sued the companies that built it. The judge refused a class action but did not rule on their own claims.',
  'Cahoo v. Fast Enterprises LLC, Case No. 2:17-cv-10657, 508 F. Supp. 3d 138, United States District Court for the Eastern District of Michigan, December 22, 2020')
s('2017-05-04', 'TX', 'trial', 'decide', 'work', 'Houston Federation of Teachers v. Houston Independent School District', 'Goes ahead in part',
  'Teachers could challenge a secret formula that scored them',
  'Houston rated teachers with a private company’s secret software. The judge saw a real fairness problem, because teachers had no meaningful way to check their scores. That claim could go to trial. Others were dismissed.',
  'Houston Federation of Teachers, Local 2415 v. Houston Independent School District, Civil Action No. H-14-1189, 251 F. Supp. 3d 1168, United States District Court for the Southern District of Texas, May 4, 2017')
s('2023-07-26', 'MA', 'trial', 'decide', 'business', 'Louis v. SafeRent Solutions, LLC', 'Goes ahead in part',
  'A company that scores tenants can be sued for housing discrimination',
  'SafeRent’s algorithm gives rental applicants a number. The company said that the landlord decides. The judge said that housing law can still reach it, because the score helps decide who gets a home. The case was later settled.',
  'Louis v. SafeRent Solutions, LLC, Case No. 1:22-cv-10800, 685 F. Supp. 3d 19, United States District Court for the District of Massachusetts, July 26, 2023')
s('2024-07-05', 'CA', 'trial', 'listen', 'privacy', 'Jones v. Peloton Interactive, Inc.', 'Goes ahead',
  'A chat tool that learns from your customers may be listening in',
  'A visitor said that the chat window on Peloton’s website passed messages to another company, which used them to improve its own AI. The judge let the privacy claims go forward. Nobody has been found at fault.',
  'Jones v. Peloton Interactive, Inc., Case No. 3:23-cv-01082, United States District Court for the Southern District of California, July 5, 2024')
s('2024-07-02', 'WA', 'trial', 'listen', 'privacy', 'Gladstone v. Amazon Web Services, Inc.', 'Goes ahead',
  'The cloud provider, not only the bank, had to answer for recorded calls',
  'A bank customer’s calls ran through an Amazon service that records and analyzes them with machine learning. The judge refused to dismiss the case against Amazon. What Amazon intended is a question for later.',
  'Gladstone v. Amazon Web Services, Inc., Case No. 2:23-cv-00491-TL, 739 F. Supp. 3d 846, United States District Court for the Western District of Washington, July 2, 2024')
s('2026-01-13', 'IL', 'trial', 'listen', 'privacy', 'Lisota v. Heartland Dental, LLC', 'Dismissed',
  'AI on a dental office’s phone line was ordinary business, a judge said',
  'A patient sued because RingCentral’s AI listened to and analyzed her calls. The judge said that real-time listening is part of the service that RingCentral sells, so the exception in federal wiretap law for ordinary business applied. The case later went to an appeals court.',
  'Lisota v. Heartland Dental, LLC, Case No. 1:25-cv-07518, United States District Court for the Northern District of Illinois, January 13, 2026')
s('2026-09-30', 'IL', 'trial', 'evidence', 'privacy', 'Doe v. Apple Inc.', 'Mostly goes ahead',
  'A jury may decide if Apple’s Photos app scans faces unlawfully',
  'Illinois users say that the Photos app makes a print of each face without their written consent. Apple wanted to end the case. The judge refused for most of it, and refused the users an early win too.',
  'Doe v. Apple Inc., Case No. 3:20-cv-00421, United States District Court for the Southern District of Illinois, September 30, 2026')
s('2019-08-08', 'c:9', 'appeals', 'evidence', 'privacy', 'Patel v. Facebook, Inc.', 'Class action allowed',
  'Making a face print without consent is a real harm, a federal appeals court said',
  'Facebook’s software studied faces in photos to suggest names. Illinois users sued under their state’s law on body data. The court said that they had suffered a real privacy harm and could sue as one group.',
  'Patel v. Facebook, Inc., No. 18-15982, 932 F.3d 1264, United States Court of Appeals for the Ninth Circuit, August 8, 2019')
s('2026-02-02', 's:MN', 'sapp', 'school', 'public', 'Matter of the University of Minnesota', 'Expulsion stands',
  'A doctoral student’s expulsion over AI on an exam is upheld',
  'Graders believed that AI had written his answers. The appeals court found enough evidence: their experience, odd sources and changing explanations. The panel had not relied on the AI-made comparison.',
  'Matter of the University of Minnesota, No. A25-0342, Minnesota Court of Appeals, February 2, 2026 (nonprecedential)')
s('2025-10-31', 'MN', 'trial', 'school', 'public', 'Yang v. Neprash', 'Dismissed',
  'The expelled student’s federal case against professors failed too',
  'The same Minnesota student also sued university officials in federal court and complained that ChatGPT had been used to check his exam. The case was dismissed. The judge did not decide whether the school’s procedure was good enough.',
  'Yang v. Neprash, Case No. 0:25-cv-00089, United States District Court for the District of Minnesota, October 31, 2025')
s('2026-11-02', 'IN', 'trial', 'school', 'public', 'Lawtone-Bowles v. Purdue University Global', 'No return for now',
  'A student expelled over AI may still argue that it was payback',
  'A school expelled a student after it found AI use and sources that do not exist. The judge did not order the school to take the student back. One claim, that the school punished a disability complaint, can go to trial. The student has appealed.',
  'Lawtone-Bowles v. Purdue University Global, Case No. 4:26-cv-00028, United States District Court for the Northern District of Indiana, November 2, 2026')
s('2026-01-28', 's:NY', 'trial', 'school', 'public', 'Matter of Newby v. Adelphi University', 'Student won',
  'A “100% AI” score was not enough to brand a student a cheat',
  'A detection program said that an essay was written by AI. The judge found the university’s decision without a valid basis and its appeal process unfair, and ordered the record wiped clean. The judge did not decide who wrote the essay.',
  'Matter of Newby v. Adelphi University, Index No. 615397/25, 89 Misc. 3d 828, Supreme Court of the State of New York, January 28, 2026')
s('2024-11-20', 'MA', 'trial', 'school', 'public', 'Harris v. Adams', 'School kept its penalty',
  'Copying AI text into homework was cheating, even without an AI rule',
  'A high school student pasted AI text, with books that do not exist, into a history project. His parents asked a judge to undo the penalty. The judge refused for now, because the school had acted reasonably.',
  'Harris v. Adams, Case No. 1:24-cv-12437, 757 F. Supp. 3d 111, United States District Court for the District of Massachusetts, November 20, 2024')
s('2026-11-09', 'MI', 'trial', 'school', 'public', 'Doe v. Regents of the University of Michigan', 'Goes ahead in part',
  'A student accused of using AI may argue disability discrimination',
  'An instructor compared a student’s papers with text made by AI and accused the student. Most claims were dismissed. The claim of discrimination because of a disability stays. Whether the comparison was right was not decided.',
  'Doe v. Regents of the University of Michigan, Case No. 2:26-cv-10451, United States District Court for the Eastern District of Michigan, November 9, 2026')
s('2026-04-08', 'KS', 'trial', 'school', 'public', 'Tell v. Lawrence Board of Education', 'Goes ahead in part',
  'Changing the software did not end a case about AI watching students',
  'A Kansas school district scanned what students wrote in their school accounts. It changed the product after they complained. The judge said that the monitoring had gone on, so the case was not over. Later rulings in this case exist.',
  'Tell v. Lawrence Board of Education, Case No. 2:25-cv-02428, United States District Court for the District of Kansas, April 8, 2026')
s('2025-05-05', 'CT', 'trial', 'school', 'public', 'Rignol v. Yale University', 'No early help',
  'Yale did not have to take back a student suspended over AI',
  'A business student was suspended for a year because the school’s committee found that he had not been open with it. Later it gave him an F for using AI on the exam. He wanted to graduate with his class. The judge refused, because the harm could be repaired later.',
  'Rignol v. Yale University, Case No. 3:25-cv-00159-SFR, United States District Court for the District of Connecticut, May 5, 2025')
s('2025-07-21', 'CA', 'trial', 'names', 'business', 'OpenAI, Inc. v. Open Artificial Intelligence, Inc.', 'OpenAI won',
  'OpenAI keeps its name',
  'Another business used “Open AI” for its own AI products. The judge ruled for OpenAI, because by November 2022 people across the country already linked the name to it.',
  'OpenAI, Inc. v. Open Artificial Intelligence, Inc., Case No. 4:23-cv-03918, 791 F. Supp. 3d 1106, United States District Court for the Northern District of California, July 21, 2025')
s('2025-11-21', 'CA', 'trial', 'names', 'business', 'Baron App, Inc. v. OpenAI, Inc.', 'Name blocked for now',
  'OpenAI had to stop calling a video feature “Cameo”',
  'The company Cameo sells personal videos from celebrities. OpenAI gave the same name to a feature in its video app Sora. The judge ordered a temporary stop, because Cameo was likely to win on its brand name.',
  'Baron App, Inc. v. OpenAI, Inc., Case No. 5:25-cv-09268, United States District Court for the Northern District of California, November 21, 2025')
s('2025-06-30', 'CA', 'trial', 'names', 'business', 'Comet ML Inc. v. Perplexity AI, Inc.', 'Partly blocked',
  'Perplexity could launch its Comet browser, but not aim its ads at AI developers',
  'A company named Comet makes tools for AI developers. The judge let Perplexity launch a browser with the same name, as long as it says who makes it and does not advertise it directly to people who build AI, until trial.',
  'Comet ML Inc. v. Perplexity AI, Inc., Case No. 4:25-cv-04088, 2025 WL 1822477, United States District Court for the Northern District of California, June 30, 2025')
s('2026-06-15', 'CA', 'trial', 'secrets', 'business', 'X.AI Corp. v. OpenAI, Inc.', 'Dismissed',
  'Asking a job candidate about past work is not stealing secrets',
  'xAI said that OpenAI hired one of its engineers to get secrets about Grok. The judge said that talking about earlier work is a normal part of hiring. The claim was dismissed for good.',
  'X.AI Corp. v. OpenAI, Inc., Case No. 3:25-cv-08133, United States District Court for the Northern District of California, June 15, 2026')
s('2025-09-17', 'WA', 'trial', 'secrets', 'business', 'DejaVuAI, Inc. v. Kapoustine', 'Use blocked for now',
  'A former technology chief may not use the company’s AI while ownership is open',
  'He says that the image-recognition software grew out of his own prototype. The company says that contracts gave it everything. Until that is decided, the judge has barred him from using or sharing its secrets.',
  'DejaVuAI, Inc. v. Kapustin, Case No. 2:25-cv-00915, United States District Court for the Western District of Washington, September 17, 2025')
s('2026-01-05', 'CA', 'trial', 'owner', 'business', 'Trinidad v. OpenAI Inc.', 'Dismissed for good',
  'Chatting with ChatGPT does not make its improvements yours',
  'A user said that OpenAI took ideas she had developed in conversations with ChatGPT and sold them. The judge called the idea “highly improbable” and ended the case.',
  'Trinidad v. OpenAI Inc., Case No. 4:25-cv-06328, United States District Court for the Northern District of California, January 5, 2026')
s('2025-11-25', 'CA', 'trial', 'secrets', 'business', 'Juries.AI, Inc. v. Sheu', 'Use blocked for now',
  'A co-founder who left an AI company must give back its files',
  'Juries.AI makes AI practice trials. It said that a former co-founder kept its confidential information. The judge ordered him to return it within 48 hours and not to use it, for the first weeks of the case.',
  'Juries.AI, Inc. v. Sheu, Case No. 5:25-cv-10188, 2025 WL 3290235, United States District Court for the Northern District of California, November 25, 2025')
s('2024-05-09', 'CA', 'trial', 'agents', 'business', 'X Corp. v. Bright Data Ltd.', 'Dismissed',
  'X could not use its own terms to stop the copying of public posts',
  'Bright Data collects public posts by machine and sells them. The judge said that X may not build a private copyright system over what its users wrote. The case is not about AI itself, but it matters to anyone who collects web data for AI.',
  'X Corp. v. Bright Data Ltd., Case No. 3:23-cv-03698-WHA, 733 F. Supp. 3d 832, United States District Court for the Northern District of California, May 9, 2024')
s('2026-10-22', 'CA', 'trial', 'company', 'business', 'Rose v. SpaceXAI LLC', 'May stay in court',
  'Grok’s terms were too easy to miss, so a customer may sue in court',
  'A customer complained that a paid Grok subscription renewed by itself. The company wanted private arbitration, as its terms say. The judge said that the notice on the sign-up page was not clear enough. The company appealed.',
  'Rose v. SpaceXAI LLC, Case No. 5:26-cv-05648, United States District Court for the Northern District of California, October 22, 2026')
s('2026-06-16', 'NY', 'trial', 'files', 'injury', 'Velez v. OnePlus Technology (Shenzhen) Co., Ltd.', 'Agreed order',
  'No confidential papers in public AI tools, closed ones are fine',
  'Both sides agreed, and the judge ordered, that confidential papers may not go into public AI tools, not even as a summary. Closed systems are allowed with safeguards, among them that they do not train on the papers for others.',
  'Velez v. OnePlus Technology (Shenzhen) Co., Ltd., Case No. 1:25-cv-02432 (RA) (HJR), United States District Court for the Southern District of New York, June 16, 2026')
s('2026-08-18', 'WA', 'trial', 'experts', 'injury', 'LeDoux v. Outliers, Inc.', 'Expert removed, case lost',
  'Invented sources in an expert’s report cost a woman her case',
  'She said that a supplement had harmed her. Her lawyer used AI to make a list of sources for the experts, and nobody caught the invented ones. The judge removed the medical expert, and no other witness could show what had caused her illness, so she lost.',
  'LeDoux v. Outliers, Inc., Case No. 3:24-cv-05808, United States District Court for the Western District of Washington, August 18, 2026')
s('2026-08-12', 'AZ', 'trial', 'experts', 'injury', 'In re Bard Implanted Port Catheter Products Liability Litigation', 'Expert mostly stays',
  'Suspecting that an expert used AI is not enough',
  'A medical device maker said that a patient-side expert had hidden AI use. The point came too late, and the judge added that “mere suspicion” does not remove a witness. Some opinions were excluded for other reasons.',
  'In re Bard Implanted Port Catheter Products Liability Litigation, Case No. 2:23-md-03081, United States District Court for the District of Arizona, August 12, 2026')
s('2015-06-05', 'c:9', 'appeals', 'decide', 'public', 'K.W. v. Armstrong', 'People protected',
  'Idaho had to explain itself before a formula cut disability care',
  'A statistical model set yearly budgets for people with disabilities in Idaho, and many were cut. The court kept an order in place: no cuts without proper notice and a fair hearing. The opinion does not call the model AI.',
  'K.W. ex rel. D.W. v. Armstrong, No. 14-35296, 789 F.3d 962, United States Court of Appeals for the Ninth Circuit, June 5, 2015')
s('2017-11-09', 's:AR', 'high', 'decide', 'public', 'Arkansas Department of Human Services v. Ledgerwood', 'Stopped for now',
  'Arkansas had to stop letting an algorithm set hours of home care',
  'Nurses used to decide how many hours of help a disabled person got. A computer system took over, and nurses could not change its answer. The state’s highest court left a temporary stop in place. The rule itself was not decided then.',
  'Arkansas Department of Human Services v. Ledgerwood, No. CV-17-183, 530 S.W.3d 336, Supreme Court of Arkansas, November 9, 2017')
s('2022-12-09', 'c:8', 'appeals', 'decide', 'public', 'Elder v. Gillespie', 'Goes ahead',
  'Officials could be sued over care cut after an algorithm’s score',
  'Arkansas later used another tool that sorts patients by algorithm. Patients lost care and sued state officials. The court let the case continue and said that people have a clear right to proper notice. It was about fair notice, not about AI as such.',
  'Elder v. Gillespie, No. 21-1826, 54 F.4th 1055, United States Court of Appeals for the Eighth Circuit, December 9, 2022')
s('2025-10-22', 'MA', 'trial', 'work', 'work', 'Saint Cyr v. JPMorgan Chase Bank, N.A.', 'Dismissed in part',
  'An AI video interview was not shown to be a lie detector',
  'Massachusetts bans lie detectors in hiring. An applicant said that an AI interview tool was one. The judge said that he had not shown that the bank used it to test honesty. Part of the case went back to state court.',
  'Saint Cyr v. JPMorgan Chase Bank, N.A., Case No. 1:25-cv-11751, 2025 WL 2977935, United States District Court for the District of Massachusetts, October 22, 2025')
s('2026-12-30', 'CA', 'trial', 'work', 'work', 'Doe 1 v. Meta Platforms, Inc.', 'Layoffs not stopped',
  'Workers who say AI picked them for layoffs could not stop them in court',
  'Former Meta employees said that AI counted sick leave against them. The judge found no proof that an automated system chose who had to leave and refused to step in. The workers can still make their case in private arbitration.',
  'Doe 1 v. Meta Platforms, Inc., Case No. 3:26-cv-07122, United States District Court for the Northern District of California, December 30, 2026')
s('2024-09-30', 'CA', 'trial', 'claims', 'business', 'Lamontagne v. Tesla, Inc.', 'Dismissed, may try again',
  'Investors could not show that Tesla lied on purpose about self-driving',
  'Pension funds listed 29 statements about when and how well Teslas would drive themselves. The judge found too little to show intent and let them rewrite the complaint.',
  'Lamontagne v. Tesla, Inc., Case No. 3:23-cv-00869, 2024 WL 4353010, United States District Court for the Northern District of California, September 30, 2024')
s('2025-05-16', 'CA', 'trial', 'harm', 'injury', 'Mendoza v. Tesla, Inc.', 'Goes ahead in part',
  'The name “Autopilot” itself may mislead, a judge said',
  'In a case over a Tesla driver’s reliance on Autopilot, the judge let the claims about false statements go forward. The claim that Tesla hid facts was dismissed for now.',
  'Mendoza v. Tesla, Inc., Case No. 3:24-cv-08738, United States District Court for the Northern District of California, May 16, 2025')
s('2025-03-28', 'MI', 'trial', 'claims', 'business', 'In re General Motors Company Securities Litigation', 'Goes ahead in part',
  'GM and Cruise must answer for some claims about robot taxis',
  'Investors said that they were told Cruise cars drove themselves when they did not fully. The judge kept the claims about being ready for business and some others, and dismissed the rest.',
  'In re General Motors Company Securities Litigation, Case No. 4:23-cv-13132, United States District Court for the Eastern District of Michigan, March 28, 2025')
s('2026-08-17', 'NY', 'trial', 'owner', 'copyright', 'Justice v. Uncharted Labs, Inc.', 'Not reopened',
  'Musicians may still try to argue that AI took their voices',
  'Artists sued the maker of Udio. A claim of unfair competition had been dismissed, and the judge did not reopen it. But the door stays open: training on a singer’s voice could raise rights that are separate from copyright.',
  'Justice v. Uncharted Labs, Inc., Case No. 1:25-cv-05026, 2026 WL 2389240, United States District Court for the Southern District of New York, August 17, 2026')
s('2025-02-26', 's:FL', 'sapp', 'harm', 'injury', 'Tesla, Inc. v. Banner', 'No punitive damages',
  'A Florida court refused punishment damages over a fatal Autopilot crash',
  'The family of a driver killed with Autopilot on wanted extra damages meant to punish Tesla. The appeals court said that the family had not shown that Tesla knew the system was likely to kill. The main claims were not decided.',
  'Tesla, Inc. v. Banner, No. 4D2023-3034, 2025 WL 610816, Florida District Court of Appeal, Fourth District, February 26, 2025')
s('2026-10-16', 'c:9', 'appeals', 'claims', 'business', 'LoSavio v. Tesla, Inc.', 'Class action undone',
  'Tesla owners lost their class action over “full self-driving” promises, for now',
  'Owners said that Tesla promised cars with everything needed to drive themselves. The appeals court said that it was wrong to assume that every buyer saw the promise. The case goes back to the trial judge.',
  'LoSavio v. Tesla, Inc., No. 25-7927, United States Court of Appeals for the Ninth Circuit, October 16, 2026 (not for publication)')
s('2026-12-07', 'PA', 'trial', 'evidence', 'public', 'Kamnik v. Commonwealth of Pennsylvania', 'Dismissed in part',
  'Having no AI policy was not enough to blame a police officer’s bosses',
  'A woman says that a state trooper made false sexual images of her with AI at work. Her claims against the state, its police and named supervisors were dismissed, the last of these for lack of detail, so they may return.',
  'Kamnik v. Commonwealth of Pennsylvania, Case No. 2:26-cv-01510, United States District Court for the Eastern District of Pennsylvania, December 7, 2026')
s('2026-12-07', 'AR', 'trial', 'evidence', 'criminal', 'United States v. Guzman', 'One charge dismissed',
  'Keeping altered images at home was treated differently from sharing them',
  'A man was charged over sexual images altered to show a real child. Investigators believed that an AI tool had made them. The judge dismissed the charge for private possession on free speech grounds, and said that sharing could still be prosecuted.',
  'United States v. Guzman, Case No. 5:26-cr-50034, United States District Court for the Western District of Arkansas, December 7, 2026')
s('2026-04-27', 's:MN', 'sapp', 'evidence', 'criminal', 'State v. Sanko', 'Convictions stand',
  '“It could be AI” is not a defense without evidence',
  'A man convicted over illegal images of children argued that AI might have made them. The Minnesota appeals court called this a guess, because nothing in the case supported it.',
  'State v. Sanko, No. A25-0726, Minnesota Court of Appeals, April 27, 2026 (nonprecedential)')
s('2026-02-10', 's:CT', 'sapp', 'evidence', 'criminal', 'State v. Dore', 'Convictions stand',
  'Connecticut needs no expert to prove that images are real, at least for now',
  'A man argued that only an expert can rule out AI in illegal images of children. The court disagreed, because he had shown no evidence about the technology. It said that better technology may one day call for another rule.',
  'State v. Dore, No. AC 47243, Connecticut Appellate Court, February 10, 2026')
s('2025-03-27', 's:MD', 'sapp', 'evidence', 'criminal', 'Brasse v. State', 'Conviction stands',
  'Maryland’s court warns that AI images with a real child’s face do real harm',
  'The case was about a real video, but the court looked ahead. AI images that use a real child’s face can be punished, it said. It left open what happens when an invented face only looks like someone.',
  'Brasse v. State, No. 1070, September Term 2023, Appellate Court of Maryland, March 27, 2025')
s('2025-03-26', 'NH', 'trial', 'calls', 'public', 'League of Women Voters of New Hampshire v. Kramer', 'Goes ahead',
  'Phone companies had to answer for calls with a cloned voice',
  'Voters received calls with an AI copy of a well-known politician’s voice. Two companies that carried the calls wanted out of the case. The judge said that they may be responsible if they knew enough and helped.',
  'League of Women Voters of New Hampshire v. Kramer, Case No. 24-cv-73-SM-TSM, 2025 DNH 042, United States District Court for the District of New Hampshire, March 26, 2025')
s('2026-09-30', 'NC', 'trial', 'price', 'business', 'United States v. RealPage, Inc.', 'Goes ahead',
  'The government’s case against rent-setting software goes forward',
  'The United States and several states say that landlords shared private data through RealPage and let it bring rents into line. “The algorithm does the work,” the judge wrote. Nobody has yet been found to have broken the law.',
  'United States v. RealPage, Inc., Case No. 1:24-cv-00710, 2026 WL 2943655, United States District Court for the Middle District of North Carolina, September 30, 2026')
s('2024-12-04', 'WA', 'trial', 'price', 'business', 'Duffy v. Yardi Systems, Inc.', 'Goes ahead',
  'Using the same pricing software can be treated like a price agreement',
  'Tenants say that landlords fed private rent data into Yardi’s software to raise rents together. The judge let the strictest kind of price-fixing claim go forward, and said that this does not mean there was a conspiracy.',
  'Duffy v. Yardi Systems, Inc., Case No. 2:23-cv-01391, 758 F. Supp. 3d 1283, United States District Court for the Western District of Washington, December 4, 2024')
s('2026-09-21', 's:CA', 'sapp', 'price', 'business', 'VHS Liquidating Trust v. MultiPlan Corp.', 'Case revived',
  'In California, an algorithm that sets what insurers pay doctors can be price fixing',
  'Hospitals say that insurers used MultiPlan’s algorithm together to pay less. A trial judge had said that such payments fall outside the law on competition. The appeals court disagreed and sent the case back.',
  'VHS Liquidating Trust v. MultiPlan Corp., No. A171914, California Court of Appeal, First Appellate District, September 21, 2026')
s('2025-06-03', 'IL', 'trial', 'price', 'business', 'In re MultiPlan Health Insurance Provider Litigation', 'Goes ahead',
  'Doctors may sue over shared payment software, but not because of the algorithm alone',
  'Health care providers say that insurers fixed payments through MultiPlan. The judge let the case go on. The judge was not convinced that the algorithm itself mixes secret data, but the other contacts were enough.',
  'In re MultiPlan Health Insurance Provider Litigation, Case No. 1:24-cv-06795, 789 F. Supp. 3d 614, United States District Court for the Northern District of Illinois, June 3, 2025')
s('2026-12-14', 'OH', 'trial', 'filing', 'immigration', 'Salarzai v. U.S. Citizenship and Immigration Services', 'Fees paid, reduced a little',
  'Time spent checking AI’s work can be billed',
  'After winning against an agency, lawyers asked for their fees. The government said that AI should have made the work cheaper. The judge answered that checking what AI writes is a duty and takes time.',
  'Salarzai v. United States Citizenship and Immigration Services, Case No. 2:26-cv-00668, United States District Court for the Southern District of Ohio, December 14, 2026')
s('2026-10-30', 'c:10', 'appeals', 'filing', 'business', 'Flux Drive Inc. v. Rong', 'Full fees stand',
  'Using AI does not by itself make a lawyer’s bill too high',
  'The losing side said that the other lawyers used AI and so had billed too many hours. The court saw no proof of it. It added that AI may lower the cost of research in other cases.',
  'Flux Drive Inc. v. Rong, Nos. 25-1308, 26-1013 and 26-1292, United States Court of Appeals for the Tenth Circuit, October 30, 2026')
s('2026-04-09', 'LA', 'trial', 'filing', 'business', 'In re Wise', '$2,750 penalty',
  'A bankruptcy lawyer pays for invented law',
  'AI wrote the papers, nobody checked them, and a case and a law cited in them did not exist. The judge ordered $2,750 and six hours of lessons on AI, in person, and removed the papers from the case.',
  'In re Wise, Case No. 25-51132, United States Bankruptcy Court for the Western District of Louisiana, April 9, 2026')
s('2024-08-22', 'NY', 'trial', 'filing', 'public', 'K.K. v. New York City Department of Education', 'ChatGPT ignored',
  'ChatGPT is no evidence of what a lawyer should cost',
  'A law firm asked ChatGPT what its hourly rates should be and gave the judge 14 pages of answers. They held “no probative information,” the judge wrote, and recommended a lower payment.',
  'K.K. v. New York City Department of Education, Case No. 1:23-cv-04430, 2024 WL 4203783, United States District Court for the Southern District of New York, August 22, 2024 (magistrate judge’s recommendation), adopted, 2024 WL 4203251 (September 16, 2024)')
s('2026-08-20', 'DE', 'trial', 'filing', 'business', 'Disruptive Resources, LLC v. Ballistic Barrier Products Inc.', 'Warning, no penalty',
  'A lawyer who reported AI mistakes was let off with a warning',
  'In a patent case, a lawyer missed one page while editing an AI draft, and it proposed the wrong meaning for the patent. The lawyer told the court. The judge gave no penalty, but said that the next mistake may bring one.',
  'Disruptive Resources, LLC v. Ballistic Barrier Products Inc., Case No. 1:24-cv-00321, United States District Court for the District of Delaware, August 20, 2026')
s('2014-05-20', 'NV', 'trial', 'files', 'business', 'Progressive Casualty Insurance Co. v. Delaney', 'AI sorting refused',
  'An insurer could not switch to computer sorting halfway through',
  'Progressive had agreed on a search method, then wanted software to pick the files to hand over. The judge said that this would only bring more disputes and delay, and ordered it to hand over what the agreed search had found.',
  'Progressive Casualty Insurance Co. v. Delaney, Case No. 2:11-cv-00678, United States District Court for the District of Nevada, May 20, 2014')
s('2020-01-09', 'NJ', 'trial', 'files', 'business', 'Lynevych v. Mercedes-Benz USA, LLC', 'AI not forced',
  'Mercedes did not have to use AI to search its files',
  'Car owners in a case about emissions wanted the company to sort its documents with software that learns. The court’s special master would not force it, but said that the question can come back if the results are poor.',
  'Lynevych v. Mercedes-Benz USA, LLC, Case No. 2:16-cv-00881, 2020 WL 103975, United States District Court for the District of New Jersey, January 9, 2020 (special master’s order)')
s('2026-10-19', 'x', 'trial', 'names', 'business', 'In re Subsup Pte. Ltd.', 'Name refused',
  'The name TALKIE was too close to TALKIE.AI',
  'The maker of a chatbot wanted to register the name TALKIE. An earlier chatbot already had TALKIE.AI. Customers could think that both come from one company, so the refusal stood.',
  'In re Subsup Pte. Ltd., Serial No. 98680779, Trademark Trial and Appeal Board, October 19, 2026 (not a precedent)')
s('2025-03-04', 'CA', 'trial', 'company', 'business', 'Musk v. OpenAI, Inc.', 'No early stop',
  'Elon Musk could not stop OpenAI’s change into a business before trial',
  'Musk and his company xAI asked for an emergency order against OpenAI. The judge said that they had not proved enough for it, and offered a fast trial on the main question instead.',
  'Musk v. OpenAI, Inc., Case No. 4:24-cv-04722, 769 F. Supp. 3d 1017, United States District Court for the Northern District of California, March 4, 2025')
s('2026-10-06', 'TN', 'trial', 'center', 'business', 'DCB Nashville, LLC v. Metropolitan Government of Nashville', 'Dismissed, may try again',
  'A data center builder lost the first round against Nashville’s pause',
  'The builder sued after the city put a pause on such projects. All claims were dismissed, most of them with a chance to return. The judge said that the ruling has nothing to do with whether data centers are a good idea.',
  'DCB Nashville, LLC v. Metropolitan Government of Nashville & Davidson County, Case No. 3:26-cv-01143, United States District Court for the Middle District of Tennessee, October 6, 2026')
s('2026-11-18', 's:LA', 'sapp', 'center', 'public', 'Gordon v. City of Shreveport', 'Approval stands',
  'Neighbors could not undo Shreveport’s approval of a data center',
  'Three residents challenged the city’s permit and secrecy agreements that the mayor and council members had signed. The appeals court noted public meetings and a complete answer to a records request, and left the permit in place.',
  'Gordon v. City of Shreveport, No. 57,203-CA, Louisiana Court of Appeal, Second Circuit, November 18, 2026')
s('2026-03-31', 's:VA', 'sapp', 'center', 'public', 'Board of County Supervisors v. Oak Valley Homeowners Association, Inc.', 'Approvals canceled',
  'Virginia neighbors stopped three data center approvals over a newspaper notice',
  'Prince William County changed its land rules for three large projects but did not announce the hearing the way the law requires. The appeals court agreed that all three approvals were invalid from the start.',
  'Board of County Supervisors v. Oak Valley Homeowners Association, Inc., No. 1584-25-4, Court of Appeals of Virginia, March 31, 2026')
s('2026-07-24', 's:MD', 'high', 'center', 'public', 'In re Frederick County Data Center Referendum Committee', 'No vote',
  'Maryland voters could not put a data center plan on the ballot',
  'Residents collected signatures for a public vote on land rules for data centers. Maryland’s highest court said that this kind of rule cannot go to a vote under the county’s charter, and that the maps in the petition were not complete.',
  'In re Frederick County Data Center Referendum Committee, No. 67, September Term 2025, 361 A.3d 965, Supreme Court of Maryland, July 24, 2026')
s('2026-10-20', 's:OH', 'high', 'center', 'public', 'State ex rel. Bristolville 25 Developer, L.L.C. v. Lordstown', 'Builder lost',
  'An Ohio village did not have to review a data center plan during its pause',
  'The builder wanted its plan judged by the rules from before the village stopped such projects. Ohio’s highest court said that it had not shown a clear right to that.',
  'State ex rel. Bristolville 25 Developer, L.L.C. v. Lordstown, No. 2025-1497, 2026-Ohio-4073, Supreme Court of Ohio, October 20, 2026')
s('2026-09-18', 's:OH', 'high', 'center', 'public', 'State ex rel. Kidd v. Clinton County Board of Elections', 'Kept off the ballot',
  'A citizens’ plan to regulate data centers stayed off an Ohio ballot',
  'Residents of Wilmington wanted a vote on rules that would also let people sue. Ohio’s highest court said that a city cannot create a new right to sue, so the plan could not go to a vote.',
  'State ex rel. Kidd v. Clinton County Board of Elections, No. 2026-1165, 2026-Ohio-3663, Supreme Court of Ohio, September 18, 2026')
s('2026-12-15', 's:GA', 'sapp', 'center', 'public', 'Oder v. Twiggs County', 'Appeal dismissed',
  'Georgia neighbors lost a data center appeal over the way they filed it',
  'They wanted to undo a county’s approval of a data center campus. In this kind of case one must first ask the court for permission to appeal. They had not, so their arguments were never decided.',
  'Oder v. Twiggs County, No. A26A1724, Court of Appeals of Georgia, December 15, 2026')
s('2026-01-27', 's:NY', 'trial', 'filing', 'business', 'Cassata v. Michael Macrina Architect, P.C.', 'Papers removed, fines',
  '“I didn’t use AI” did not save a lawyer whose cases were invented',
  'The lawyer said that the false cases came from another brief, copied without checking. The judge was not convinced, but said that it did not matter: either way the paper was removed, and the lawyer and the firm were penalized.',
  'Cassata v. Michael Macrina Architect, P.C., Index No. 617183/2025, 2026 NY Slip Op 26014, New York Supreme Court, January 27, 2026')
s('2026-08-04', 'CT', 'trial', 'filing', 'business', 'Barteca Holdings LLC v. Tacobarn Newtown LLC', '$3,500 penalty',
  'In a fight between taco restaurants, a lawyer pays for AI’s mistakes',
  'The lawyer for the restaurant that was sued used AI for research and did not check it. The judge ordered $3,500 and a report to the disciplinary committee. The restaurant itself got a second chance to file.',
  'Barteca Holdings LLC v. Tacobarn Newtown LLC, Case No. 3:26-cv-00250, 2026 WL 2253785, United States District Court for the District of Connecticut, August 4, 2026')
s('2026-04-30', 'NY', 'trial', 'filing', 'business', 'Superb Motors Inc. v. Deo', '$1,500 penalty',
  'A lawyer who represented himself pays $1,500 for invented cases',
  'The cases came from AI. The judge found no proof that the lawyer knew they were false, and so did not report the matter to the disciplinary committee.',
  'Superb Motors Inc. v. Deo, Case No. 2:23-cv-06188, 2026 WL 1179837, United States District Court for the Eastern District of New York, April 30, 2026')
s('2026-05-21', 'CA', 'trial', 'filing', 'immigration', 'Xiong v. Wofford', 'Warning, no penalty',
  'Don’t ask ChatGPT whether ChatGPT is right',
  'A law student used ChatGPT to write court papers and then to check them, and it approved cases that do not exist. The judge gave no penalty, but warned that AI should not be used to check legal sources.',
  'Xiong v. Wofford, Case No. 1:25-cv-02004, United States District Court for the Eastern District of California, May 21, 2026')
s('2026-08-06', 'NY', 'trial', 'owner', 'copyright', 'In re OpenAI, Inc., Copyright Infringement Litigation (news)', 'One claim ended',
  'The New York Times drops one of its claims against OpenAI',
  'News publishers had blamed OpenAI and Microsoft for copying by ChatGPT’s users. After a Supreme Court ruling in another case they withdrew the claim that the companies helped those users, and it is closed for good. This order does not touch the claim that the companies themselves copied articles.',
  'In re OpenAI, Inc., Copyright Infringement Litigation, Case No. 1:23-cv-11195, United States District Court for the Southern District of New York, August 6, 2026')
s('2025-04-04', 'NY', 'trial', 'owner', 'copyright', 'New York Times Co. v. Microsoft Corp.', 'Mostly goes ahead',
  'The newspapers’ case against ChatGPT goes forward',
  'The New York Times and other publishers say that OpenAI and Microsoft copied their articles to train AI. The judge kept the main copyright claims, older copying included, and dismissed some side claims.',
  'New York Times Co. v. Microsoft Corp., Case No. 1:23-cv-11195 and related cases, 777 F. Supp. 3d 283, United States District Court for the Southern District of New York, April 4, 2025')
s('2025-10-06', 'CA', 'trial', 'owner', 'copyright', 'Concord Music Group, Inc. v. Anthropic PBC', 'Goes ahead',
  'Music publishers keep all their claims over song lyrics in Claude',
  'The publishers say that Claude was trained on their lyrics and repeats them to users. The judge refused to dismiss the claims that Anthropic is responsible for what users receive. Whether any law was broken is not decided.',
  'Concord Music Group, Inc. v. Anthropic PBC, Case No. 5:24-cv-03811, 2025 WL 4808984, United States District Court for the Northern District of California, October 6, 2025')
s('2025-08-21', 'NY', 'trial', 'owner', 'copyright', 'Dow Jones & Company, Inc. v. Perplexity AI, Inc.', 'Goes ahead',
  'Perplexity must face The Wall Street Journal’s owner in New York',
  'The publishers say that Perplexity’s AI copies their news and puts invented text under their names. The company wanted the case dismissed or moved to California. The judge refused both.',
  'Dow Jones & Company, Inc. v. Perplexity AI, Inc., Case No. 1:24-cv-07984, 797 F. Supp. 3d 305, United States District Court for the Southern District of New York, August 21, 2025')
s('2026-09-02', 'NY', 'trial', 'files', 'copyright', 'Encyclopaedia Britannica, Inc. v. Perplexity AI, Inc.', 'Partly granted',
  'Perplexity must show what its AI reads, and Britannica helps to pay',
  'Britannica wanted more data on what the AI pulls from the web and what users do. The judge allowed one more copy of the content and six months of user records, with $6,000 a month from Britannica’s side toward the cost.',
  'Encyclopaedia Britannica, Inc. v. Perplexity AI, Inc., Case No. 1:25-cv-07546, 2026 WL 2593275, United States District Court for the Southern District of New York, September 2, 2026')
s('2025-06-25', 'CA', 'trial', 'owner', 'copyright', 'In re Mosaic LLM Litigation', 'Claim added',
  'Authors may add Databricks’ newer AI model to their case',
  'Five authors say that their books were used to train AI models. The judge let them add a newer model, DBRX, and more books. Whether the new claim is strong enough was left for later.',
  'In re Mosaic LLM Litigation, Case No. 3:24-cv-01451, 2025 WL 1755650, United States District Court for the Northern District of California, June 25, 2025')
s('2026-10-02', 'CA', 'trial', 'owner', 'copyright', 'Ted Entertainment, Inc. v. ByteDance Inc.', 'Goes ahead',
  'YouTube creators may sue TikTok’s owner over videos used to train AI',
  'They say that ByteDance got around YouTube’s protections to download their videos. The judge found the story believable enough for the case to go on. It is not proven.',
  'Ted Entertainment, Inc. v. ByteDance Inc., Case No. 3:25-cv-10933, United States District Court for the Northern District of California, October 2, 2026')
s('2026-10-30', 'NY', 'trial', 'owner', 'copyright', 'Ace Cam, Inc. v. Runway AI, Inc.', 'Goes ahead',
  'A video AI company must answer for downloads from YouTube',
  'Two video makers say that Runway got past YouTube’s protections to collect training videos. The judge in New York let the case go forward. Runway’s side of the facts comes later.',
  'Ace Cam, Inc. v. Runway AI, Inc., Case No. 1:26-cv-01362, 2026 WL 3268747, United States District Court for the Southern District of New York, October 30, 2026')
s('2026-05-05', 'CA', 'trial', 'owner', 'copyright', 'Nazemian v. NVIDIA Corp.', 'Goes ahead in part',
  'NVIDIA must answer for tools that helped customers copy books',
  'Authors say that NVIDIA trained AI on pirated books and gave customers scripts to download the same collection. The claim about the customers stays. A second claim, that NVIDIA profited from copying it could control, was dismissed with leave to try again.',
  'Nazemian v. NVIDIA Corp., Case No. 4:24-cv-01454, 2026 WL 1229583, United States District Court for the Northern District of California, May 5, 2026')
s('2025-12-01', 'NY', 'trial', 'evidence', 'privacy', 'Schottenstein v. Wakefern Food Corp.', 'Dismissed',
  'A New York shopper lost a case over face scanning in a grocery store',
  'Fairway stores use face recognition against theft. The shopper said that this broke New York’s laws on biometrics and on consumers. The judge dismissed every claim, with a chance to ask for another try.',
  'Schottenstein v. Wakefern Food Corp., Case No. 1:25-cv-08635, United States District Court for the Southern District of New York, December 1, 2025')
s('2025-02-18', 'CA', 'trial', 'evidence', 'privacy', 'Sheppard v. Fantasia Trading LLC', 'Dismissed',
  'Delivery drivers lost a case over doorbell cameras that know faces',
  'Drivers in Illinois said that customers’ eufy cameras scanned their faces. The court had no power over the maker, Anker. The seller, it said, was not shown to have collected or held any scans.',
  'Sheppard v. Fantasia Trading LLC, Case No. 5:23-cv-02407, United States District Court for the Central District of California, February 18, 2025')
s('2024-12-10', 'GA', 'trial', 'evidence', 'criminal', 'Reid v. Bartholomew', 'Moved to another court',
  'A Georgia man says that face recognition got him jailed for a crime in Louisiana',
  'The man says that he had never been to Louisiana. An officer there, he says, relied only on a Clearview AI match and did not tell the judge who signed the warrant. The Georgia court had no power over the officer and sent the case to Louisiana.',
  'Reid v. Bartholomew, Civil Action No. 1:23-CV-04035-JPB, United States District Court for the Northern District of Georgia, transferred to the Eastern District of Louisiana as Case No. 2:24-cv-02844, December 10, 2024')
s('2021-02-10', 'CA', 'trial', 'listen', 'privacy', 'Lopez v. Apple Inc.', 'Dismissed, may try again',
  'The Siri recording case stumbled at the start',
  'iPhone owners said that Siri turned on by accident and that contractors heard the recordings. The judge wanted them to show that their own private talks were recorded, and let them rewrite the complaint.',
  'Lopez v. Apple Inc., Case No. 4:19-cv-04577, 519 F. Supp. 3d 672, United States District Court for the Northern District of California, February 10, 2021')
s('2026-07-07', 'CA', 'trial', 'listen', 'privacy', 'Thele v. Google LLC', 'Dismissed, may try again',
  'Fear that Gemini reads your Gmail is not enough to sue',
  'Two users said that Google’s AI was switched on in their mail, chats and calls. They did not say what data of theirs it had opened or used, so the judge dismissed the case and gave them 21 days to rewrite it.',
  'Thele v. Google LLC, Case No. 5:25-cv-09704, United States District Court for the Northern District of California, July 7, 2026')
s('2025-07-07', 'WA', 'trial', 'listen', 'privacy', 'Garner v. Amazon.com, Inc.', 'Class action approved in part',
  'Alexa owners may sue Amazon together over saved recordings',
  'Amazon keeps recordings and uses them to train its systems. People who registered an Alexa device may go on as one group under Washington’s consumer law. People who were only in the room may not, at least not for money under wiretap laws.',
  'Garner v. Amazon.com, Inc., Case No. 2:21-cv-00750, 2025 WL 1911088, United States District Court for the Western District of Washington, July 7, 2025')
s('2025-09-02', 'DC', 'trial', 'company', 'business', 'United States v. Google LLC (remedies)', 'Google keeps Chrome',
  'ChatGPT changed the outcome of the Google search case',
  'After finding an illegal monopoly, the judge had to choose the remedy. Google keeps Chrome but must share some search data and give up exclusive deals, also for its AI app. “The emergence of GenAI changed the course of this case,” the judge wrote.',
  'United States v. Google LLC, Civil Action No. 20-3010, 803 F. Supp. 3d 18, United States District Court for the District of Columbia, September 2, 2025')
s('2026-08-04', 'AL', 'trial', 'company', 'business', 'Timberline Holdings III, LLC v. Oron', 'Moved to another court',
  'Investors in a fake AI company end up suing each other',
  'The founder of Joonko invented customers and sales for its AI hiring software. Some investors then sued others who had put in money. The Alabama judge sent the main claim to Delaware without deciding who is right.',
  'Timberline Holdings III, LLC v. Oron, Case No. 2:25-cv-01001, United States District Court for the Northern District of Alabama, August 4, 2026')
s('2025-05-29', 'KS', 'trial', 'justice', 'criminal', 'United States v. Jackson', 'Evidence stays in',
  'Police may follow a car for a day with AI cameras, without a warrant',
  'Cameras that read license plates helped officers find a car. The judge said that nine photos in one day do not show the private details of a person’s life. A wider network that follows people everywhere may be judged differently.',
  'United States v. Jackson, Case No. 6:24-cr-10010, 2025 WL 1530574, United States District Court for the District of Kansas, May 29, 2025')
s('2025-06-09', 'OH', 'trial', 'justice', 'criminal', 'United States v. Sturdivant', 'Evidence stays in',
  'Searching plate cameras for “black Chevrolet” needed no warrant',
  'Investigators described a car in words and the camera database found it. The judge allowed this, and noted that AI could make such systems far more revealing and change the answer one day.',
  'United States v. Sturdivant, Case No. 1:22-cr-00615, 786 F. Supp. 3d 1098, United States District Court for the Northern District of Ohio, June 9, 2025')
s('2024-09-18', 's:OH', 'sapp', 'justice', 'criminal', 'State v. Rankin', 'Sent back',
  'A judge may not do private research on crime software',
  'Software called Cybercheck placed a suspect near a murder. The trial judge looked into it alone and threw the report out. The appeals court sent the question back, to be decided only on what both sides presented.',
  'State v. Rankin, No. 30754, 250 N.E.3d 912, Ohio Court of Appeals, Ninth District, September 18, 2024')
s('2025-06-11', 'MI', 'trial', 'filing', 'copyright', 'Hunt v. Morissette', 'Request refused',
  'AI’s legal theories did not help a man who sued Alanis Morissette',
  'After losing, he asked an AI program whether the singer’s lawyers had done something wrong and gave its answers to the judge. The judge refused to change the order to pay $3,284.61 and advised him not to rely on AI again.',
  'Hunt v. Morissette, Case No. 2:24-cv-12947, United States District Court for the Eastern District of Michigan, June 11, 2025')
s('2026-09-24', 'MI', 'trial', 'filing', 'public', 'Chirece C. v. Commissioner of Social Security', '$500 penalty',
  'A lawyer in a disability case pays $500 for two invented citations',
  'The judge noticed them. The lawyer admitted using AI for the brief and not checking it. The penalty is the lawyer’s, not the client’s.',
  'Chirece C. v. Commissioner of Social Security, Case No. 2:25-cv-11554, United States District Court for the Eastern District of Michigan, September 24, 2026')
s('2026-09-22', 's:ID', 'high', 'filing', 'reputation', 'Posey v. Bushnell', 'Judgment stands',
  'Idaho’s highest court doubts that AI was not used, and says it does not matter',
  'A woman who owed $1,176,000 for false posts about a man appealed without a lawyer, citing law that was wrong. She denied using AI. The court said that the trouble such papers cause counts more than where they came from.',
  'Posey v. Bushnell, No. 52072, Supreme Court of Idaho, September 22, 2026')
s('2025-06-24', 's:MT', 'high', 'filing', 'family', 'Angelo v. Allen', 'Order stands',
  'Montana’s court allows AI, but not cases that don’t exist',
  'A mother appealed a protection order that her daughter had won. Her cases “might be persuasive if they existed,” the court wrote. It said that its rules do not forbid AI, and did not consider her arguments.',
  'Angelo v. Allen, No. DA 24-0574, 2025 MT 135N, Supreme Court of Montana, June 24, 2025 (memorandum opinion, not a precedent)')
s('2026-08-05', 's:CA', 'sapp', 'filing', 'business', 'Southland Homes & Real Estate and Investment, LLC v. Lam', '$4,000 in penalties',
  'The supervising lawyer paid more than the one who used AI',
  'In an eviction case, a lawyer used ChatGPT and Gemini and filed cases that do not exist. The lawyer who signed pays $1,500. The one in charge pays $2,500.',
  'Southland Homes & Real Estate and Investment, LLC v. Lam, No. JAD26-04, Appellate Division of the Superior Court of California, August 5, 2026')
s('2025-11-25', 'CT', 'trial', 'filing', 'criminal', 'Andre v. Warden, FCI Danbury', 'Request thrown out',
  'A prisoner answers for what somebody else’s AI wrote',
  'A helper wrote his court paper with AI and added a picture of his signature. The paper held invented law, and he was not open about who wrote it. The judge warned him and threw the request out for good.',
  'Andre v. Warden, FCI Danbury, Case No. 3:24-cv-01295, 827 F. Supp. 3d 294, United States District Court for the District of Connecticut, November 25, 2025')
s('2023-06-22', 'NY', 'trial', 'filing', 'injury', 'Mata v. Avianca, Inc.', '$5,000 penalty',
  'The case that made ChatGPT famous in court',
  'A passenger sued an airline over a knee injury. His lawyers cited cases that ChatGPT had invented. They and their firm paid $5,000 and had to write to every judge whose name appeared in a fake opinion.',
  'Mata v. Avianca, Inc., Case No. 1:22-cv-01461, 678 F. Supp. 3d 443, United States District Court for the Southern District of New York, June 22, 2023')
s('2024-01-30', 'c:2', 'appeals', 'filing', 'injury', 'Park v. Kim', 'Lawyer reported',
  'One invented case was enough to report a lawyer',
  'The lawyer asked ChatGPT for a case, did not read it, and put it in a brief. It did not exist. The appeals court sent the lawyer to its disciplinary panel and ordered that the client get a copy of the decision.',
  'Park v. Kim, No. 22-2057, 91 F.4th 610, United States Court of Appeals for the Second Circuit, January 30, 2024')
s('2025-07-17', 'FL', 'trial', 'filing', 'business', 'ByoPlanet International, LLC v. Johansson', 'Cases dismissed',
  'Invented cases cost a company four lawsuits',
  'Its lawyer used ChatGPT without checking, again and again. The judge dismissed all four cases, which can be filed anew, and ordered the lawyer to pay the other side for the time spent on the false parts.',
  'ByoPlanet International, LLC v. Johansson, Case No. 0:25-cv-60630, 792 F. Supp. 3d 1341, United States District Court for the Southern District of Florida, July 17, 2025')
s('2025-01-08', 'CA', 'trial', 'listen', 'privacy', 'Tate v. VITAS Healthcare Corp.', 'Goes ahead',
  'A hospice company must answer for AI that studied its phone calls',
  'The software recorded callers and sorted what they said. Because its maker could use the calls for its own purposes, the judge said, it may count as a stranger listening in. That is enough for the case to go on.',
  'Tate v. VITAS Healthcare Corp., Case No. 2:24-cv-01327, 762 F. Supp. 3d 949, United States District Court for the Eastern District of California, January 8, 2025')
s('2024-05-28', 'CA', 'trial', 'listen', 'privacy', 'Turner v. Nuance Communications, Inc.', 'Goes ahead in part',
  'Bank customers may sue over AI that checks who is calling by voice',
  'They say that software recorded their calls to Chase and made a print of their voices without asking. The claims about recording go on. A claim under a law on voice lie detectors does not, for now.',
  'Turner v. Nuance Communications, Inc., Case No. 4:22-cv-05827, 735 F. Supp. 3d 1169, United States District Court for the Northern District of California, May 28, 2024')
s('2026-04-15', 'NY', 'trial', 'owner', 'copyright', 'Sony Music Entertainment v. Uncharted Labs, Inc.', 'Goes ahead',
  'Record companies may sue the maker of Udio over songs taken from YouTube',
  'They say that the AI music company pulled songs off YouTube and got around its protections. Whether those protections count under the law needs more facts, the judge said, so the claim stays.',
  'Sony Music Entertainment v. Uncharted Labs, Inc., Case No. 1:24-cv-04777, United States District Court for the Southern District of New York, April 15, 2026')
s('2026-05-12', 'c:3', 'appeals', 'evidence', 'privacy', 'McGoveran v. Amazon Web Services, Inc.', 'Companies won',
  'Illinois voiceprint law did not reach Amazon’s servers in Virginia',
  'People in Illinois called an insurer, and software checked their voices. The strict Illinois law on biometrics did not apply, the court said, because Amazon’s part happened elsewhere. Its partner Pindrop was exempt.',
  'McGoveran v. Amazon Web Services, Inc., No. 24-3215, 175 F.4th 439, United States Court of Appeals for the Third Circuit, May 12, 2026')
s('2026-02-09', 'c:4', 'appeals', 'decide', 'business', 'Oliver v. Navy Federal Credit Union', 'Partly revived',
  'Borrowers get another chance to challenge a mortgage formula together',
  'Nine applicants say that a lender’s partly automatic system turned down minority borrowers more often. They may not seek money as one group, but the court reopened the question of a group order to change the system.',
  'Oliver v. Navy Federal Credit Union, No. 24-1656, 167 F.4th 106, United States Court of Appeals for the Fourth Circuit, February 9, 2026')
s('2023-09-11', 'IL', 'trial', 'decide', 'business', 'Huskey v. State Farm Fire & Casualty Co.', 'Goes ahead in part',
  'State Farm must answer for software that sorts insurance claims',
  'Two Black homeowners say that the software flags people like them for more checks and longer waits. The judge found that believable and kept the main claim. Others were dismissed.',
  'Huskey v. State Farm Fire & Casualty Co., Case No. 1:22-cv-07014, 2023 WL 5848164, United States District Court for the Northern District of Illinois, September 11, 2023')
s('2025-03-27', 'OH', 'trial', 'claims', 'business', 'In re Upstart Holdings, Inc. Securities Litigation (class action)', 'Class action approved',
  'Shareholders may sue together over promises about a lending AI',
  'Upstart said that its AI judged borrowers better than usual credit scores and adjusted quickly when the economy changed. Shareholders say that this was not true. They may now go on as one group. Nothing is proven.',
  'In re Upstart Holdings, Inc. Securities Litigation, Case No. 2:22-cv-02935, 348 F.R.D. 612, United States District Court for the Southern District of Ohio, March 27, 2025')
s('2026-09-30', 'OH', 'trial', 'claims', 'business', 'In re Upstart Holdings, Inc. Securities Litigation (investor)', 'Goes ahead in part',
  'A board member must answer for “our model changes in real time”',
  'The sentence about Upstart’s AI stood in a yearly report that a board member signed. Shareholders say that it was false. The judge let them sue this person and an investment firm, but not on the theory that the two controlled the company.',
  'In re Upstart Holdings, Inc. Securities Litigation, Case No. 2:22-cv-02935, United States District Court for the Southern District of Ohio, September 30, 2026')
s('2025-06-06', 'CA', 'trial', 'claims', 'business', 'In re Vicor Securities Litigation', 'Dismissed, may try again',
  'Hopes of supplying NVIDIA’s AI chips were not proven to be a lie',
  'Traders who bet against Vicor lost money when its chief spoke of big orders ahead. NVIDIA then chose other parts. The judge said that they had not shown a false statement or a wish to mislead.',
  'In re Vicor Securities Litigation, Case No. 3:24-cv-04196, United States District Court for the Northern District of California, June 6, 2025')
s('2026-10-14', 'DC', 'trial', 'decide', 'public', 'Tax Analysts v. Internal Revenue Service', 'Partly for each side',
  'The tax office may hide how its AI picks audits, but must explain why all of it',
  'A publisher asked for the papers that describe the AI models used to choose which large partnerships to audit. The judge agreed that they hold information that may stay secret, but told the IRS to show why not one part can be released.',
  'Tax Analysts v. Internal Revenue Service, Case No. 1:25-cv-01409, United States District Court for the District of Columbia, October 14, 2026')
s('2026-09-22', 'x', 'trial', 'decide', 'public', 'Trax International Corp. v. United States', 'Army won',
  'AI helped to review bids for an Army contract, and the contract stands',
  'The losing bidder said that reviewers had leaned on AI. The judge put the AI reviews on the record, but the bidder could not point to a mistake that came from AI. “More is needed,” the judge wrote, to undo an award.',
  'Trax International Corp. v. United States, Case No. 1:26-cv-00796, United States Court of Federal Claims, September 22, 2026')
s('2026-10-28', 'x', 'trial', 'claims', 'public', 'QTC Medical Services, Inc. v. United States', 'Government won',
  'Is “predictive analytics” AI? For one government contract, close enough',
  'Optum got extra credit for AI in its bid to run military health services. A rival said that the tool was not really AI. The request had not defined the word, the judge said, so the agency’s view was reasonable.',
  'QTC Medical Services, Inc. v. United States, Case No. 1:26-cv-00683, United States Court of Federal Claims, October 28, 2026')
s('2026-06-25', 'DE', 'trial', 'owner', 'copyright', 'Deloitte Consulting LLP v. Sagitec Solutions LLC', 'Left to the jury',
  'Who owns code that a program wrote? A Delaware jury will decide',
  'Deloitte says that a rival copied its software. The rival answered that a computer had produced the files. The judge mentioned rulings on AI and said that the jury must decide how much of the work was Deloitte’s own.',
  'Deloitte Consulting LLP v. Sagitec Solutions LLC, Case No. 1:23-cv-00325, 2026 WL 1882936, United States District Court for the District of Delaware, June 25, 2026')
s('2026-07-28', 'CA', 'trial', 'agents', 'business', 'Capconvert, LLC v. Brown', 'May be in contempt',
  'Keeping AI agents running can break a court order',
  'A former employee built AI agents that the company says learned from its secrets. The court had ordered a stop, and the agents went on. The judge said that this, and a delay in handing over a computer, may be contempt of court.',
  'Capconvert, LLC v. Brown, Case No. 3:26-cv-02149, United States District Court for the Northern District of California, July 28, 2026')
s('2026-11-04', 's:CA', 'sapp', 'experts', 'criminal', 'Gillespie v. Superior Court', 'Request denied',
  'An expert used AI to arrange a report, and the opinion still counted',
  'A woman charged with theft asked for treatment instead of a trial. The expert against her had used AI to organize the report. The judge had found that the opinion was still the expert’s own, and the appeals court accepted that.',
  'Gillespie v. Superior Court, No. D088222, California Court of Appeal, Fourth Appellate District, November 4, 2026 (not published)')
s('2026-03-04', 'x', 'trial', 'names', 'business', 'In re OpenAI OpCo, LLC', 'Partly refused',
  '“ChatGPT” only describes what it does, but the name became famous',
  'The trademark board agreed that chat plus GPT describes a chatbot. OpenAI’s request can still go on, because people have come to know the name as one company’s product. Whether “GPT” is free for all was not decided.',
  'In re OpenAI OpCo, LLC, Serial No. 97733261, Trademark Trial and Appeal Board, March 4, 2026 (not a precedent)')
s('2022-04-18', 'c:9', 'appeals', 'agents', 'business', 'hiQ Labs, Inc. v. LinkedIn Corp.', 'Collecting could go on',
  'Collecting public LinkedIn pages is probably not hacking',
  'hiQ used robots to read public profiles and sold forecasts about employees. LinkedIn ordered it to stop. The court let it go on during the case, since a page open to everyone may not need permission under the hacking law. Other claims stayed open.',
  'hiQ Labs, Inc. v. LinkedIn Corp., No. 17-16783, 31 F.4th 1180, United States Court of Appeals for the Ninth Circuit, April 18, 2022')
s('2022-02-14', 'IL', 'trial', 'evidence', 'privacy', 'In re Clearview AI, Inc., Consumer Privacy Litigation', 'Goes ahead in part',
  'Free speech does not protect scanning billions of faces without consent',
  'Clearview took photographs from the internet and measured the faces with AI. It said that this was speech. The judge disagreed at this stage and kept the claims under Illinois’s biometric law. Some other claims were dismissed.',
  'In re Clearview AI, Inc., Consumer Privacy Litigation, Case No. 1:21-cv-00135, 585 F. Supp. 3d 1111, United States District Court for the Northern District of Illinois, February 14, 2022')
s('2025-05-16', 'CA', 'trial', 'work', 'work', 'Mobley v. Workday, Inc. (group case)', 'Group case approved for now',
  'Job seekers over 40 may join one case against Workday’s AI',
  'They say that its software scores and sorts applicants in a way that hurts older people. The judge let others across the country be told and join. Whether the software really does that is not decided.',
  'Mobley v. Workday, Inc., Case No. 3:23-cv-00770, United States District Court for the Northern District of California, May 16, 2025')
s('2023-07-11', 'c:7', 'appeals', 'files', 'privacy', 'Dinerstein v. Google, LLC', 'Dismissed',
  'A patient could not sue over records given to Google to train AI',
  'A Chicago hospital shared years of patient records, without names, to build software that predicts illness. A patient sued. The court said that no real harm had been shown, so there was nothing to decide.',
  'Dinerstein v. Google, LLC, No. 20-3134, 73 F.4th 502, United States Court of Appeals for the Seventh Circuit, July 11, 2023')
s('2026-03-23', 'OR', 'trial', 'filing', 'family', 'Couvrette v. Wisnovsky', '$94,704 to the other side',
  'Two lawyers pay more than $94,000 after false citations in a family winery fight',
  'The lawyer who filed the papers with invented law pays $80,498.72. The local lawyer who lent a name to the case and did little pays $14,205.66. Their clients’ claims had already been dismissed for good. Appeals are pending.',
  'Couvrette v. Wisnovsky, Case No. 1:21-cv-00157, 2026 WL 800566, United States District Court for the District of Oregon, March 23, 2026')
s('2026-09-23', 's:OR', 'sapp', 'filing', 'family', 'R. M. v. Mohr', '$250 penalty',
  'Oregon charges less when a person without a lawyer admits the mistake',
  'A man appealed a restraining order with three cases that AI had invented. The usual price there is $500 for each. He apologized, and the court asked for $250 in all. The restraining order stays.',
  'R. M. v. Mohr, No. A188092, 353 Or. App. 182, Oregon Court of Appeals, September 23, 2026')
s('2026-05-18', 's:MA', 'trial', 'filing', 'public', 'Wilder v. President and Fellows of Harvard College', 'Lawyer not admitted',
  'Invented cases in Wyoming cost a lawyer a place in a Massachusetts trial',
  'The AI tool that made up the cases was built by or for the lawyer’s own firm, and a Wyoming court had fined the lawyer $1,000. When the same lawyer asked to join a case against Harvard, the Massachusetts judge said no.',
  'Wilder v. President and Fellows of Harvard College, No. 2384CV01461-BLS, Massachusetts Superior Court, May 18, 2026')
s('2025-05-06', 'SC', 'trial', 'harm', 'public', 'Pimentel v. Artificial Intelligence', 'Dismissed',
  'Somebody sued “Artificial Intelligence,” and the case ended over paperwork',
  'The only defendant was named “Artificial Intelligence.” The man did not fix his papers or give a new address, so the judge dismissed the case without deciding whether AI can be sued.',
  'Pimentel v. Artificial Intelligence, Case No. 9:25-cv-00642, United States District Court for the District of South Carolina, May 6, 2025')
s('2026-10-29', 's:IN', 'sapp', 'filing', 'family', 'Nabors v. Nabors', 'Warning, no penalty',
  'Indiana warns a father who cited a case that AI made up',
  'He had lost custody and had to pay $4,000 for the mother’s lawyer. The appeals court left that in place and told everyone, lawyers included, to check what AI finds.',
  'Nabors v. Nabors, No. 26A-DC-00699, Indiana Court of Appeals, October 29, 2026 (memorandum decision)')
s('2026-11-12', 's:MA', 'sapp', 'filing', 'family', 'Care and Protection of Veda', 'Warning, no penalty',
  'A former foster parent gets a warning over AI’s invented cases',
  'She wanted to appeal too late in a case about a child. The court refused. It noted that AI had made up cases in her brief, and that the next time may bring a penalty.',
  'Care and Protection of Veda, No. 26-P-0430, Massachusetts Appeals Court, November 12, 2026 (summary decision)')
s('2022-04-26', 's:NY', 'high', 'justice', 'criminal', 'People v. Wakefield', 'Conviction stands',
  'New York lets DNA software speak in court without showing its code',
  'TrueAllele compares mixed DNA by computer. A man convicted with its help wanted to see the source code. New York’s highest court said that scientists accept the method and that the software is not a witness to be questioned.',
  'People v. Wakefield, 38 N.Y.3d 367, 2022 NY Slip Op 02771, New York Court of Appeals, April 26, 2022')
s('2023-11-16', 's:PA', 'high', 'justice', 'criminal', 'Commonwealth v. Weeden', 'Report allowed',
  'Pennsylvania lets a gunshot-detection report be used at trial',
  'Microphones record a bang, algorithms place it, and a person checks it. Pennsylvania’s highest court said that the short report made for police is not testimony, so its author does not have to come to court.',
  'Commonwealth v. Weeden, No. 19 WAP 2022, Supreme Court of Pennsylvania, November 16, 2023')
s('2023-11-08', 's:FL', 'sapp', 'justice', 'criminal', 'J.A.R. v. State', 'Evidence allowed',
  'A Florida court accepts ShotSpotter as good enough science',
  'In a case about a minor, an expert explained how the system finds gunshots. The appeals court agreed that the method passed the test for scientific evidence.',
  'J.A.R. v. State, No. 4D2022-2469, 374 So. 3d 25, Florida District Court of Appeal, Fourth District, November 8, 2023')
s('2021-03-26', 'WI', 'trial', 'justice', 'criminal', 'Henderson v. Stensberg', 'State won',
  'A risk score that was low could not have cost a prisoner his parole',
  'A Black prisoner said that the COMPAS risk software is biased and kept him in prison. His own scores were the lowest possible, so the judge said that they could not be the reason.',
  'Henderson v. Stensberg, Case No. 3:18-cv-00555, 2021 WL 1221249, United States District Court for the Western District of Wisconsin, March 26, 2021')
s('2026-03-05', 'NY', 'trial', 'secrets', 'work', 'Palantir Technologies, Inc. v. Jain', 'Partly stopped',
  'Palantir may not stop former staff from working for an AI rival',
  'Three people left for an AI company. The judge ordered two of them not to recruit Palantir’s staff and the third not to use its secrets. The rest of what Palantir asked for was refused.',
  'Palantir Technologies, Inc. v. Jain, Case No. 1:25-cv-08985, 2026 WL 622007, United States District Court for the Southern District of New York, March 5, 2026')
s('2024-06-11', 'WA', 'trial', 'calls', 'privacy', 'Barton v. Pinnacle Home Improvements LLC', 'Goes ahead',
  'What you tell a company’s chatbot, you tell the company',
  'A man wrote to a website chatbot, which called itself “a Live Person,” that he lived in Washington and wanted no more calls. They continued. The judge said that the company knew, even if only a robot had read it.',
  'Barton v. Pinnacle Home Improvements LLC, Case No. 3:24-cv-05142, 2024 WL 2943805, United States District Court for the Western District of Washington, June 11, 2024')
s('2024-02-27', 'CA', 'trial', 'listen', 'privacy', 'Delgado v. Meta Platforms, Inc.', 'Goes ahead in part',
  'A recording that could identify you is already a voiceprint',
  'A woman in Illinois says that Meta turned her voice on Messenger into data. Meta said that it never used it to recognize her. The judge answered that it is enough if the data could do so. Two smaller claims were dismissed for now.',
  'Delgado v. Meta Platforms, Inc., Case No. 3:23-cv-04181, 718 F. Supp. 3d 1146, United States District Court for the Northern District of California, February 27, 2024')
s('2024-02-26', 'IL', 'trial', 'work', 'work', 'Deyerler v. HireVue, Inc.', 'Goes ahead in part',
  'Job applicants may sue over AI that studied their faces in video interviews',
  'Six people in Illinois say that HireVue measured their faces while software rated how they answered. The company said that the Illinois law does not reach it. The judge kept most claims and dismissed one.',
  'Deyerler v. HireVue, Inc., Case No. 1:22-cv-01284, 2024 WL 774833, United States District Court for the Northern District of Illinois, February 26, 2024')
s('2025-07-18', 'NY', 'trial', 'filing', 'work', 'Chakma v. Sushi Katsuei Inc.', 'Left open',
  '“The detector says 86% AI” did not settle anything',
  'In a case about restaurant wages, workers’ lawyers ran the other side’s letters through an AI detector and told the judge the result. The judge drew no conclusion from it, and set a hearing on whether the letters misstated the law.',
  'Chakma v. Sushi Katsuei Inc., Case No. 1:23-cv-07804, United States District Court for the Southern District of New York, July 18, 2025')
s('2025-01-14', 's:CA', 'sapp', 'harm', 'public', 'City and County of San Francisco v. Public Utilities Commission', 'Waymo may drive',
  'San Francisco could not stop Waymo’s driverless taxis',
  'The city said that the state had brushed aside safety when it let Waymo charge for rides without a driver. The appeals court found that the state had considered and answered those worries.',
  'City and County of San Francisco v. Public Utilities Commission, No. A169262, 108 Cal. App. 5th 22, California Court of Appeal, First Appellate District, January 14, 2025')
s('2025-05-23', 'CA', 'trial', 'experts', 'copyright', 'Concord Music Group, Inc. v. Anthropic PBC (expert)', 'Part of a report removed',
  'Claude invented a citation in its own maker’s court case',
  'A lawyer for Anthropic asked Claude to format a source for an expert’s statement, and it made up the title and the authors. The judge removed that paragraph. The same order let the music publishers keep their own unused tests of Claude private.',
  'Concord Music Group, Inc. v. Anthropic PBC, Case No. 5:24-cv-03811, 2025 WL 1482734, United States District Court for the Northern District of California, May 23, 2025')
s('2025-04-23', 'NY', 'trial', 'experts', 'injury', 'Ferlito v. Harbor Freight Tools USA, Inc.', 'Expert allowed',
  'Asking ChatGPT after the report was written did no harm',
  'In a case over a tool that came apart, an expert checked his finished opinion with ChatGPT. The other side wanted him out. The judge let him stay, because he had used ChatGPT only after writing the report and had not relied on it.',
  'Ferlito v. Harbor Freight Tools USA, Inc., Case No. 2:20-cv-05615, United States District Court for the Eastern District of New York, April 23, 2025')
s('2026-05-07', 'CA', 'trial', 'secrets', 'work', 'Summit Therapeutics Inc. v. Yan', 'Agreed order',
  'A court order now names AI platforms as a place where secrets may not go',
  'A drug company said that a former employee had copied 876 files. Without admitting anything, she agreed to a permanent order. It bars giving the information to anyone, “any artificial intelligence platform or service” included.',
  'Summit Therapeutics Inc. v. Yan, Case No. 3:26-cv-02032, United States District Court for the Southern District of California, May 7, 2026')
s('2024-10-10', 's:NY', 'trial', 'experts', 'family', 'Matter of Weber', 'Expert not believed',
  'An expert who checked his numbers with Copilot could not explain how',
  'In a dispute over a family trust, an expert used Microsoft Copilot to check his figures but could not recall what he had asked it. The judge found his work unreliable, mainly for other reasons, and said that lawyers must say in advance when evidence was made with AI.',
  'Matter of Weber, File No. 1845-4/B, 2024 NY Slip Op 24258, Surrogate’s Court of New York, Saratoga County, October 10, 2024')
s('2024-05-28', 'c:11', 'appeals', 'evidence', 'injury', 'Snell v. United Specialty Insurance Company', 'Insurer won',
  'A federal appeals judge asked ChatGPT what an ordinary word means',
  'The case was about what an insurance policy covers, and the insurer won. One judge added his own opinion. He proposed that courts consider AI models as one more aid, next to dictionaries, for the ordinary meaning of words. That part is his own view, not a rule.',
  'Snell v. United Specialty Insurance Company, No. 22-12581, 102 F.4th 1208, United States Court of Appeals for the Eleventh Circuit, May 28, 2024')
s('2025-10-01', 's:NY', 'trial', 'filing', 'business', 'Ader v. Ader', 'Client and lawyers must pay',
  '“Use of AI is not the problem per se,” a New York judge wrote. Not checking it is',
  'A family was in court over a $13 million loan that went bad. The son’s side filed papers that cited things that did not exist. The client and the lawyers must together pay what that cost the other side.',
  'Ader v. Ader, Index No. 653917/2024, 2025 NY Slip Op 51563(U), Supreme Court of the State of New York, New York County, October 1, 2025')
s('2026-01-27', 'VA', 'trial', 'justice', 'privacy', 'Schmidt v. City of Norfolk', 'City won',
  'Cameras that read every license plate did not break the Constitution in Norfolk',
  'Two drivers sued over the city’s Flock cameras, which photograph passing cars and use AI to read their plates. The judge said that the system, as it stands today, is not an illegal search. The drivers appealed.',
  'Schmidt v. City of Norfolk, Case No. 2:24-cv-00621, 819 F. Supp. 3d 492, United States District Court for the Eastern District of Virginia, January 27, 2026')
s('2026-11-19', 'AL', 'trial', 'justice', 'criminal', 'United States v. Jones', 'Evidence stays in',
  'Police may look up 30 days of one car’s camera records, an Alabama judge said',
  'Investigators found a suspect through the Flock network of license plate cameras and then checked where the car had been seen. The judge called the records “episodic snapshots” on public roads and let the evidence in.',
  'United States v. Jones, Case No. 3:26-cr-00213, 2026 WL 3563036, United States District Court for the Middle District of Alabama, November 19, 2026')
s('2007-02-27', 'c:9', 'appeals', 'filing', 'business', 'Frankfort Digital Services, Ltd. v. Kistler (In re Reynoso)', 'Software company lost',
  'Long before ChatGPT, a court said that software can practice law without a license',
  'A website sold an “expert system” that filled in bankruptcy forms and chose what the customer could keep. The appeals court said that such personal legal choices are a lawyer’s work, even when a program makes them.',
  'Frankfort Digital Services, Ltd. v. Kistler (In re Reynoso), No. 04-17190, 477 F.3d 1117, United States Court of Appeals for the Ninth Circuit, February 27, 2007')
s('2022-03-23', 'IL', 'trial', 'school', 'privacy', 'Patterson v. Respondus, Inc.', 'Goes ahead in part',
  'Students may sue over software that watched their faces during online exams',
  'Students in Illinois say that a program used to guard exams scanned their faces without written consent. The judge let main claims against the software company go on. Others were dismissed or sent back to state court.',
  'Patterson v. Respondus, Inc., Case No. 1:20-cv-07692, 593 F. Supp. 3d 783, United States District Court for the Northern District of Illinois, March 23, 2022')
s('2022-07-11', 'IL', 'trial', 'work', 'work', 'Karling v. Samsara Inc.', 'Goes ahead',
  'A truck driver may sue over an AI camera that studied his face',
  'A driver’s employer put an AI camera in his truck to spot tired or distracted driving. He says that it took face data without consent. The judge refused to dismiss his case against the camera’s maker.',
  'Karling v. Samsara Inc., Case No. 1:22-cv-00295, 610 F. Supp. 3d 1094, United States District Court for the Northern District of Illinois, July 11, 2022')
s('2024-08-06', 'IL', 'trial', 'owner', 'privacy', 'Brantley v. Prisma Labs, Inc.', 'Dismissed, may try again',
  '“My photo may be in the training data” was not enough to sue',
  'A man sued the maker of the Lensa picture app. He said that its AI had learned from billions of online photos and that his were probably among them. The judge wanted facts showing that his own photos were used.',
  'Brantley v. Prisma Labs, Inc., Case No. 1:23-cv-01566, 2024 WL 3673727, United States District Court for the Northern District of Illinois, August 6, 2024')
s('2024-05-07', 'NY', 'trial', 'evidence', 'privacy', 'Gross v. Madison Square Garden Entertainment Corp.', 'Arena won',
  'Madison Square Garden could use face recognition to keep opposing lawyers out',
  'The arena scanned visitors’ faces to find and remove lawyers from firms that were suing it. The judge called this use “objectionable” but said that it did not break the New York City law on selling or profiting from body data. The case was closed.',
  'Gross v. Madison Square Garden Entertainment Corp., Case No. 1:23-cv-03380, 2024 WL 2055343, United States District Court for the Southern District of New York, May 7, 2024')
s('2023-06-15', 'c:7', 'appeals', 'company', 'injury', 'Citizens Insurance Company of America v. Wynndalco Enterprises, LLC', 'Insurer must defend',
  'An insurer must defend a reseller of face recognition software',
  'A small company bought Clearview AI’s product and resold it on its way to the Chicago police. It was sued over face data, and its insurer refused to help. The appeals court said that the insurer must pay for the defense.',
  'Citizens Insurance Company of America v. Wynndalco Enterprises, LLC, No. 22-2313, 70 F.4th 987, United States Court of Appeals for the Seventh Circuit, June 15, 2023')
s('2016-11-01', 'AR', 'trial', 'decide', 'public', 'Jacobs v. Gillespie', 'Patient won',
  'A state may not cut home care by algorithm without explaining it',
  'After a computer assessment, Arkansas told an elderly woman that she would get fewer hours of care. The judge ordered the state to keep the 2015 hours until it does a new assessment and sends a notice that explains the cut, including the part the algorithm played.',
  'Jacobs v. Gillespie, Case No. 3:16-cv-00119, United States District Court for the Eastern District of Arkansas, November 1, 2016')
s('2026-08-18', 'MA', 'trial', 'owner', 'copyright', 'UMG Recordings, Inc. v. Suno Inc.', 'New claim allowed',
  'Record companies may argue that Suno broke YouTube’s lock to get its training music',
  'They say that the AI music maker got around a YouTube protection to download songs. The judge let them add that claim, without deciding if it is true. On the same day the judge refused to add 61,026 more songs to this case, and left open a separate lawsuit about them.',
  'UMG Recordings, Inc. v. Suno Inc., Case No. 1:24-cv-11611, United States District Court for the District of Massachusetts, August 18, 2026')
s('2025-05-22', 's:CA', 'sapp', 'evidence', 'privacy', 'Renderos v. Clearview AI, Inc.', 'Goes ahead',
  'Clearview AI could not end a California privacy case early',
  'Two organizations and four people sued over a face database built from online photos. Clearview said that the lawsuit attacked its free speech. The appeals court disagreed and let the case go on.',
  'Renderos v. Clearview AI, Inc., No. A167179, California Court of Appeal, First Appellate District, May 22, 2025 (unpublished)')
s('2024-02-13', 's:MO', 'sapp', 'filing', 'work', 'Kruse v. Karlen', 'Must pay $10,000',
  'He hired an online “consultant” who used AI. The fake cases cost him $10,000',
  'A man who owed an employee wages wrote his own appeal with help he found online. He said that he did not know AI would be used. The court threw out the appeal and made him pay her.',
  'Kruse v. Karlen, No. ED111172, 692 S.W.3d 43, Missouri Court of Appeals, Eastern District, February 13, 2024')
s('2024-12-26', 's:CO', 'sapp', 'filing', 'business', 'Al-Hamim v. Star Hearthstone, LLC', 'Warned, not fined',
  'Colorado gave a tenant one free pass for AI-invented cases',
  'A tenant without a lawyer sued his landlords over a bad carpet and lost. His appeal cited cases that AI had made up. It was the first such case for the state’s appeals court, so it only warned everyone that the next one may be punished.',
  'Al-Hamim v. Star Hearthstone, LLC, No. 24CA0190, 2024 COA 128, 564 P.3d 1117, Colorado Court of Appeals, December 26, 2024')
s('2025-10-29', 's:MD', 'sapp', 'filing', 'family', 'Mezu v. Mezu', 'Lawyer reported',
  'The law clerk asked ChatGPT. The lawyer who signed was reported',
  'In a family case, a clerk found cases with ChatGPT and some did not exist. The lawyer said that he had not used AI himself. His client still won the appeal, but the court sent his name to the state’s lawyer discipline office.',
  'Mezu v. Mezu, No. 361, September Term 2025, 346 A.3d 181, Appellate Court of Maryland, October 29, 2025')
s('2026-04-03', 'c:6', 'appeals', 'filing', 'criminal', 'United States v. Farris', 'Lawyer removed',
  'A lawyer’s AI tool came from a big legal publisher. He lost his place in the case and his fee',
  'A court-appointed lawyer wrote an appeal with a legal AI product and did not check the quotes, and some were false. The appeals court removed him, refused to pay him and reported him. His client gets a new lawyer.',
  'United States v. Farris, No. 25-5623, 171 F.4th 920, United States Court of Appeals for the Sixth Circuit, April 3, 2026')
s('2025-05-06', 'CA', 'trial', 'filing', 'injury', 'Lacey v. State Farm General Insurance Co.', 'Law firms must pay $31,100',
  'Fake cases from AI almost ended up in an official order',
  'One lawyer made an outline with AI tools and passed it to another large firm, and nobody checked it. The official deciding the dispute was nearly convinced: “That’s scary.” The two firms, not the client, must pay.',
  'Lacey v. State Farm General Insurance Co., Case No. 2:24-cv-05205, 2025 WL 1363069, United States District Court for the Central District of California, May 6, 2025')
s('2025-07-18', 'IL', 'trial', 'filing', 'business', 'In re Martin', '$5,500 and a class on AI',
  'A bankruptcy lawyer was sent to a class on AI',
  'He asked ChatGPT for cases and “assumed that an AI program would not fabricate quotes entirely.” He and his firm must pay $5,500, and he and a senior colleague must attend a session about AI in person.',
  'In re Martin, Case No. 24-13368, 670 B.R. 636, United States Bankruptcy Court for the Northern District of Illinois, July 18, 2025')
s('2023-06-23', 'CA', 'trial', 'listen', 'privacy', 'Valenzuela v. The Kroger Co.', 'Dismissed, may try again',
  'A store may keep a record of its own chatbot conversations',
  'A shopper said that Kroger secretly recorded her chat on its website. The judge said that a company does not spy on a conversation it is part of. Her claim about the outside chat company needed more facts.',
  'Valenzuela v. The Kroger Co., Case No. 2:22-cv-06382, United States District Court for the Central District of California, June 23, 2023')
s('2025-06-09', 'MS', 'trial', 'work', 'work', 'Ferris v. Amazon.com Services, LLC', 'Amazon won',
  'An employee suggested an AI safety tool and could not claim it later',
  'A worker proposed software that studies pictures of accidents, at a meeting about safety. He said that Amazon used his idea without credit or pay. The judge dismissed the case for good.',
  'Ferris v. Amazon.com Services, LLC, Case No. 3:24-cv-00304, 778 F. Supp. 3d 879, United States District Court for the Northern District of Mississippi, June 9, 2025')
s('2026-11-16', 'OH', 'trial', 'evidence', 'criminal', 'United States v. Miller', 'Goes to trial',
  'Is it a crime to keep illegal AI images at home? An Ohio judge would not say yet',
  'A man charged over sexual images of children says that they were made by AI and kept at home. A federal appeals court in Chicago had protected that in another case. This judge called the question disputed and wants the facts first.',
  'United States v. Miller, Case No. 1:25-cr-00572, United States District Court for the Northern District of Ohio, November 16, 2026')
s('2026-07-20', 'CA', 'trial', 'owner', 'copyright', 'Bartz v. Anthropic PBC (settlement)', 'Settlement approved',
  'Anthropic’s $1.5 billion deal with authors is final',
  'The money covers 482,460 works on an agreed list, about $3,000 for each before costs. The authors’ lawyers asked for $187.5 million and got about $101.6 million. The deal does not cover what Claude writes, or anything Anthropic does after August 2025.',
  'Bartz v. Anthropic PBC, Case No. 3:24-cv-05417, Docket No. 680, United States District Court for the Northern District of California, July 20, 2026')
s('2026-03-30', 'CA', 'trial', 'agents', 'business', 'Reddit, Inc. v. Anthropic PBC', 'Back to state court',
  'Reddit’s case against Anthropic is about broken promises, not copyright',
  'Reddit says that Anthropic’s robots copied its pages to train Claude, against its terms of use. Anthropic wanted a federal court and copyright law. The judge sent the case back to a California state court. Nobody has decided yet who is right.',
  'Reddit, Inc. v. Anthropic PBC, Case No. 3:25-cv-05643, Docket No. 60, United States District Court for the Northern District of California, March 30, 2026')
# Added January 2, 2027, second wave. Each answer came from the opinion itself through the research tool.
s('2022-02-28', 's:CA', 'sapp', 'justice', 'criminal', 'People v. Davis', 'Software accepted',
  'A California appeals court accepts DNA software called STRmix',
  'A shoelace carried DNA from several people, too mixed for an analyst to read. STRmix, a program used in many crime labs, worked out the odds. The court found it widely accepted by scientists. Whether the defense may see its code was not decided.',
  'People v. Davis, No. C089567, 75 Cal. App. 5th 694, Court of Appeal of California, Third Appellate District, February 28, 2022')
s('2026-08-19', 's:NY', 'trial', 'justice', 'criminal', 'People v. Torres', 'Identification stands',
  'A New York judge calls a face match a lead, not proof',
  'Police software compared a camera picture with a photo database and returned a name. Two witnesses then picked the same person from photos. The judge let their choice stand and did not count the software’s match as a reason for the arrest. The police had not shown a proper basis for the arrest itself, so what came out of it may not be used.',
  'People v. Torres, Docket No. CR-005945-25NY, 2026 NY Slip Op 51332(U), Criminal Court of the City of New York, New York County, August 19, 2026 (unpublished)')
s('2021-03-05', 'c:6', 'appeals', 'justice', 'criminal', 'United States v. Gissantaner', 'Software accepted',
  'DNA software may be used even when only 7 percent of a sample points to the accused',
  'STRmix gave odds of 49 million to 1 from a handful of cells on a gun. A trial judge had kept the result out. The appeals court let it in, and added that the jury may still hear about its weak points and about other ways the cells could have got there.',
  'United States v. Gissantaner, No. 19-2305, 990 F.3d 457, United States Court of Appeals for the Sixth Circuit, March 5, 2021')
s('2019-11-01', 's:NE', 'high', 'justice', 'criminal', 'State v. Simmer', 'Software accepted',
  'Nebraska’s highest court accepts DNA software, but not forever',
  'TrueAllele linked the accused to DNA on a knife handle and a doorknob. The court found no mistake in letting the jury hear it. It added that the ruling does not bind every later case, because science can change.',
  'State v. Simmer, No. S-18-500, 935 N.W.2d 167, Supreme Court of Nebraska, November 1, 2019')
s('2021-12-16', 's:TN', 'sapp', 'justice', 'criminal', 'State v. Watkins', 'Software accepted',
  'In Tennessee, DNA software goes to the jury without a test of its reliability first',
  'TrueAllele analyzed mixed DNA from a pants pocket. A state law lets DNA analysis in without first proving the method. The court held that the law covers software too. The defense may attack it in front of the jury.',
  'State v. Watkins, No. M2020-00035-CCA-R3-CD, 648 S.W.3d 235, Court of Criminal Appeals of Tennessee, December 16, 2021')
s('2025-09-03', 's:NY', 'trial', 'justice', 'criminal', 'People v. Heuermann', 'Software accepted',
  'New DNA software may be used in the Gilgo Beach murder case',
  'A lab read DNA from hairs without roots and used a program called IBDGem to compare it with a suspect. The defense said that the odds looked stronger than they should. The judge found the method accepted by scientists and allowed it at trial.',
  'People v. Heuermann, Case No. 73544-24, 2025 NY Slip Op 25203, Supreme Court of New York, Suffolk County, September 3, 2025')
s('2024-09-05', 'c:9', 'appeals', 'justice', 'criminal', 'United States v. Russell', 'Judgment undone',
  'A judge must check DNA software before the jury hears it',
  'The trial judge let in a STRmix result and said only that the expert was qualified. The appeals court said that this is not enough: the method itself must be found reliable. It undid the judgment and sent the case back for that check.',
  'United States v. Russell, No. 22-50056, 2024 WL 4054382, United States Court of Appeals for the Ninth Circuit, September 5, 2024 (unpublished)')
s('2024-06-10', 'CA', 'trial', 'justice', 'criminal', 'United States v. Ortiz', 'Software result kept out',
  'Odds of 542 million to one were kept from the jury',
  'The analyst told STRmix that five people had touched a gun. The judge found that it was likely six or more, a mix the lab had not shown the software could handle. The result stayed out of the trial.',
  'United States v. Ortiz, Case No. 3:21-cr-02503, 736 F. Supp. 3d 895, United States District Court for the Southern District of California, June 10, 2024')
s('2025-08-22', 'OK', 'trial', 'justice', 'criminal', 'United States v. Ramirez Acosta', 'Camera alert allowed',
  'One picture of a license plate in Tulsa was not a search',
  'A Flock camera read a plate that was listed as stolen and alerted a deputy within minutes. The judge said that a plate on a public road is open to everyone, so no warrant was needed. Whether Oklahoma’s own camera law was broken was not decided.',
  'United States v. Ramirez Acosta, Case No. 4:25-cr-00239, 2025 WL 2427700, United States District Court for the Northern District of Oklahoma, August 22, 2025')
s('2025-11-26', 'TN', 'trial', 'evidence', 'criminal', 'United States v. Ostein', 'Face search allowed',
  'Police may run a face search against public web pictures without a warrant',
  'Tennessee investigators asked another agency to compare a known photo with pictures on public websites. The judge said that nobody can expect privacy in pictures posted for all to see, and refused to throw out the result.',
  'United States v. Ostein, Case No. 3:24-cr-00048, United States District Court for the Middle District of Tennessee, November 26, 2025')
s('2022-01-14', 's:OH', 'sapp', 'justice', 'criminal', 'State v. Carter', 'Stop upheld',
  'A gunshot alert and an empty street at 1 a.m. were enough for a stop',
  'Officers reached the area of a ShotSpotter alert within four minutes and found one person there. The court upheld the stop because of all the facts together. It did not decide how reliable the alert system is, because nobody had asked in time.',
  'State v. Carter, No. 29091, 2022-Ohio-91, 183 N.E.3d 611, Court of Appeals of Ohio, Second District, January 14, 2022')
s('2020-03-11', 'c:7', 'appeals', 'justice', 'criminal', 'United States v. Rickmon', 'Stop upheld',
  'A gunshot detector backed by 911 calls justified stopping a car',
  'ShotSpotter reported gunfire, and callers did too. An officer stopped the only car leaving the street. The court upheld the stop and left open whether a single alert, with nothing else, would ever be enough.',
  'United States v. Rickmon, No. 19-2054, 952 F.3d 876, United States Court of Appeals for the Seventh Circuit, March 11, 2020')
s('2018-12-14', 's:IA', 'high', 'justice', 'criminal', 'State v. Guise', 'Sentence stands',
  'Iowa’s highest court leaves the question of risk scores at sentencing open',
  'A lower court had said that no law allows Iowa judges to use a risk score when they sentence. The highest court erased that decision, because the point had not been raised properly, and kept the sentence. It did not say whether such scores are fair.',
  'State v. Guise, No. 17-0589, 921 N.W.2d 26, Supreme Court of Iowa, December 14, 2018 (amended February 25, 2019)')
s('2022-06-23', 's:WI', 'high', 'justice', 'criminal', 'State v. Nimmer', 'Stop upheld',
  'In Wisconsin, a gunshot alert plus nervous movements justified a stop',
  'Officers arrived within a minute of a ShotSpotter report and saw one person, who seemed to hide something. The state’s highest court upheld the stop because of all these facts, not the alert alone.',
  'State v. Nimmer, No. 2020AP878-CR, 975 N.W.2d 598, Supreme Court of Wisconsin, June 23, 2022')
s('2026-05-19', 's:PA', 'high', 'justice', 'criminal', 'Commonwealth v. Foster', 'Stop upheld',
  'Pennsylvania’s highest court counts a gunshot alert as one reason among several',
  'Two ShotSpotter alerts sent police to a Pittsburgh street at night. The only two people there tried to avoid them. The court upheld the stop on all the facts together, and refused to count a vague claim that the area has much crime.',
  'Commonwealth v. Foster, No. 12 WAP 2024, 356 A.3d 747, Supreme Court of Pennsylvania, May 19, 2026')
s('2010-06-09', 's:IN', 'high', 'justice', 'criminal', 'Malenchik v. State', 'Allowed, with limits',
  'An early ruling: a risk score may guide a sentence, but not lengthen it',
  'An Indiana judge saw test scores that predicted new crimes. The state’s highest court allowed judges to look at such scores when they decide how a sentence is served. The scores alone may not make it longer or shorter.',
  'Malenchik v. State, No. 79S02-0908-CR-365, 928 N.E.2d 564, Supreme Court of Indiana, June 9, 2010')
s('2025-10-14', 's:VA', 'sapp', 'justice', 'criminal', 'Commonwealth v. Church', 'No warrant needed',
  'Virginia police may look up license plate cameras without a warrant',
  'A Norfolk judge had said that Flock cameras, which photograph every passing car, need a warrant. The appeals court reversed: the system simply took pictures of a car on public roads. The case went back for trial.',
  'Commonwealth v. Church, Record No. 0737-25-1, 2025 WL 2908089, Court of Appeals of Virginia, October 14, 2025 (unpublished)')
s('2026-04-07', 's:VA', 'sapp', 'justice', 'criminal', 'Robinson v. Commonwealth', 'No warrant needed',
  'Police in Norfolk, Virginia need no warrant to look up a car in the city’s plate cameras',
  'Norfolk police used the city’s Flock cameras to find pictures of a car. The court held that still pictures of a car and its plate on public streets are not a search under the Constitution, so police need no warrant to look at them. The ruling is limited to this system and the way it was used.',
  'Robinson v. Commonwealth, Record No. 1912-24-1, 87 Va. App. 262, Court of Appeals of Virginia, April 7, 2026')
s('2020-05-04', 'c:9', 'appeals', 'justice', 'criminal', 'United States v. Yang', 'Evidence allowed',
  'The court avoids the big question about a private database of license plates',
  'Tow trucks and repossession cars feed plates and locations into a large private database. An inspector used it to find a rented car. The court let the evidence in because the rental had run out, and did not say whether such searches usually need a warrant.',
  'United States v. Yang, No. 18-10341, 958 F.3d 851, United States Court of Appeals for the Ninth Circuit, May 4, 2020')
s('2026-12-07', 'c:7', 'appeals', 'justice', 'privacy', 'Scholl v. Illinois State Police', 'Case dismissed',
  'Collecting license plates on Illinois expressways is not a search, a federal appeals court says',
  'Two drivers asked the court to stop state cameras that record every plate with date, time and place. The court upheld the dismissal of their case. It left open whether looking up one person’s trips in that data would be a search.',
  'Scholl v. Illinois State Police, No. 25-1847, 2026 WL 3769939, United States Court of Appeals for the Seventh Circuit, December 7, 2026')
s('2026-03-17', 'c:5', 'appeals', 'justice', 'criminal', 'United States v. Porter', 'No warrant needed',
  'License plate readers do not follow a person the way a phone does',
  'Police in Gautier, Mississippi used plate readers to find a car. The court said that cameras at a few fixed points give only glimpses, unlike phone records that show every move. No warrant was needed.',
  'United States v. Porter, No. 25-60163, 170 F.4th 381, United States Court of Appeals for the Fifth Circuit, March 17, 2026')
s('2026-01-29', 's:WA', 'sapp', 'justice', 'criminal', 'State v. Simonson', 'Case revived',
  'Camera pictures erased after 30 days do not end a criminal case in Washington',
  'A Flock camera’s pictures were gone before the defense could see them, and a judge dismissed the case. The appeals court brought it back: a photo of a plate in plain view does not invade private life, even under the state’s strict privacy rule.',
  'State v. Simonson, No. 40732-2-III, Court of Appeals of Washington, Division Three, January 29, 2026 (unpublished)')
s('2014-05-12', 'c:9', 'appeals', 'harm', 'public', 'Green v. City and County of San Francisco', 'Goes to a jury',
  'A plate reader got one digit wrong, and a driver was held at gunpoint',
  'The reader took a 3 for a 7 and reported a stolen car. Officers did not check the plate with their own eyes before the stop. The court said that a jury may decide whether trusting the machine was reasonable. An early warning about unchecked automated alerts.',
  'Green v. City and County of San Francisco, No. 11-17892, 751 F.3d 1039, United States Court of Appeals for the Ninth Circuit, May 12, 2014')
s('2023-12-04', 'MN', 'trial', 'justice', 'public', 'Perryman v. City of Bloomington', 'One claim goes on',
  'A Minnesota county must answer for an arrest blamed on a face recognition error',
  'Kylese Perryman was arrested for robberies after a wrong match. Hennepin County asked to be dropped from the case. The judge dismissed the constitutional claims against it but kept the claim of false arrest under state law.',
  'Perryman v. City of Bloomington, Case No. 0:23-cv-01984, 704 F. Supp. 3d 961, United States District Court for the District of Minnesota, December 4, 2023')
s('2025-08-06', 's:MD', 'sapp', 'justice', 'criminal', 'Johnson v. State', 'Conviction reversed',
  'Maryland prosecutors told the defense about a face search one week before trial. That was too late',
  'Face recognition had pointed police to the accused in the first place. The late notice did not even name the software. The court said that the defense had no fair chance to test it, and that the trial judge should have dismissed the case.',
  'Johnson v. State, No. 413, September Term, 2024, Appellate Court of Maryland, August 6, 2025 (unreported)')
s('2024-10-30', 'c:2', 'appeals', 'justice', 'criminal', 'United States v. Maher', 'Conviction stands',
  'A computer match is not the same as a person looking, a New York appeals court says',
  'Google’s software matched a file to a known illegal image and reported it. Police then opened it without a warrant. The court said that they needed one, because nobody at Google had looked at that file. The conviction stood, since police had acted in good faith.',
  'United States v. Maher, No. 23-6181-cr, 120 F.4th 297, United States Court of Appeals for the Second Circuit, October 30, 2024')
s('2026-07-09', 'c:11', 'appeals', 'justice', 'criminal', 'United States v. Brillhart', 'Match is enough',
  'Another appeals court says that a computer match is as good as a look',
  'Google’s software matched a file to an image that an employee had checked before. This court held that police could open the same file without a warrant, the opposite of the answer given in New York. The convictions stood, with a new sentence to be set.',
  'United States v. Brillhart, Nos. 24-13226 and 24-13232, 181 F.4th 1181, United States Court of Appeals for the Eleventh Circuit, July 9, 2026')
s('2026-12-07', 'NJ', 'trial', 'decide', 'immigration', 'Paredes v. Warden of Delaney Hall Detention Facility', 'Release ordered',
  'Immigration officers could not explain what their risk software did',
  'A computer form with a risk score was offered as proof that an officer had weighed the case of a detained person. The judge found no evidence of how the tool works or whether a human decided anything, and ordered release. Using software was not forbidden.',
  'Paredes v. Warden of Delaney Hall Detention Facility, Case No. 1:26-cv-13925, 2026 WL 3769841, United States District Court for the District of New Jersey, December 7, 2026')
s('2025-02-20', 's:DC', 'high', 'evidence', 'criminal', 'Ross v. United States', 'Conviction reversed',
  'Three judges discuss what ChatGPT thinks about a dog in a hot car',
  'The majority found too little evidence that a dog suffered in a parked car. The judge who disagreed had asked ChatGPT; the majority tested it too and warned against trusting its confidence. A third judge called both uses good examples: a tool, not the decision.',
  'Ross v. United States, No. 23-CM-1067, 331 A.3d 220, District of Columbia Court of Appeals, February 20, 2025')
s('2024-08-13', 's:MD', 'high', 'evidence', 'criminal', 'Mooney v. State', 'Video allowed',
  'Maryland’s highest court looks ahead to fake video',
  'The court said how to show that a video is genuine: enough proof that a reasonable juror could believe it. The chief justice added that AI fakes are a real concern and may need new rules, but that nothing in this case pointed to AI.',
  'Mooney v. State, No. 32, September Term, 2023, 487 Md. 701, 321 A.3d 91, Supreme Court of Maryland, August 13, 2024')
s('2024-08-27', 'c:3', 'appeals', 'feeds', 'injury', 'Anderson v. TikTok, Inc.', 'Case revived',
  'When TikTok recommends a video, the recommendation is TikTok’s own speech',
  'A 10-year-old girl died after the “For You” page showed her a dangerous challenge. A law protects sites from blame for what users post. The court said that the protection does not cover what TikTok’s own algorithm chose to promote, and let her mother’s case go on.',
  'Anderson v. TikTok, Inc., No. 22-3061, 116 F.4th 180, United States Court of Appeals for the Third Circuit, August 27, 2024')
s('2026-11-23', 's:NY', 'high', 'feeds', 'injury', 'Patterson v. Meta Platforms, Inc.', 'Cases dismissed',
  'New York’s highest court: social media design did not cause a mass shooting in the eyes of the law',
  'Families of the victims said that addictive feeds had radicalized the shooter. The court dismissed the cases because the crime was too extraordinary to trace back to the design. It did not decide whether the law that protects websites also covers algorithms. One judge partly disagreed.',
  'Patterson v. Meta Platforms, Inc., Index No. 805896/2023, 2026 NY Slip Op 06927, New York Court of Appeals, November 23, 2026')
s('2026-04-28', 'c:9', 'appeals', 'feeds', 'injury', 'Doe 1 v. Meta Platforms, Inc.', 'Dismissal stands',
  'Facebook is not liable for violence that its algorithm is said to have fed',
  'Rohingya refugees said that Facebook was designed to spread hate against them in Myanmar. The court upheld the dismissal: under its earlier decisions, the law that protects websites from blame for users’ posts covers such claims.',
  'Doe 1 v. Meta Platforms, Inc., No. 24-1672, 174 F.4th 1159, United States Court of Appeals for the Ninth Circuit, April 28, 2026')
s('2026-12-30', 'CA', 'trial', 'feeds', 'public', 'TikTok Inc. v. Bonta', 'Law not blocked',
  'California’s ban on addictive feeds for children under 16 survives its first test',
  'TikTok, Meta and YouTube asked the judge to stop a new state law against personalized feeds and autoplay for young users. They did not show that a feed run by an algorithm is likely protected speech. The ruling is not final on whether the law is valid.',
  'TikTok Inc. v. Bonta, Case No. 5:26-cv-13201, with Nos. 5:26-cv-14588 and 5:26-cv-13204, United States District Court for the Northern District of California, December 30, 2026')
s('2026-08-05', 'CA', 'trial', 'feeds', 'public', 'Meta Platforms, Inc. v. Bonta', 'Law not blocked',
  'A judge lets California enforce its rules on algorithmic feeds for now',
  'The companies said that their feeds are a form of speech. On the evidence so far, the judge was not convinced that feeds built from each user’s behavior express anything. More evidence could change the answer.',
  'Meta Platforms, Inc. v. Bonta, Case No. 5:25-cv-09792, with Nos. 5:25-cv-09789 and 5:25-cv-09795, 2026 WL 2260373, United States District Court for the Northern District of California, August 5, 2026')
s('2026-12-31', 's:DE', 'trial', 'feeds', 'injury', 'Kenevan v. TikTok LLC', 'Case dismissed',
  'A Delaware judge protects TikTok where a federal appeals court did not',
  'Parents said that TikTok’s algorithm put a deadly challenge in their children’s feeds. The judge dismissed the case under the law that protects websites from blame for users’ videos. In 2024 a federal appeals court had allowed a similar case to go on.',
  'Kenevan v. TikTok LLC, C.A. No. N25C-02-073 PAW, Superior Court of Delaware, December 31, 2026')
s('2023-11-14', 'CA', 'trial', 'feeds', 'injury', 'In re Social Media Adolescent Addiction', 'Partly goes ahead',
  'In the large social media addiction case, claims about the recommendation algorithm fell away first',
  'Hundreds of families and schools say that the platforms are built to hook children. The judge let part of the case go on. Claims that the algorithm itself is a defective product were barred, because fixing it would change what the sites publish.',
  'In re Social Media Adolescent Addiction/Personal Injury Products Liability Litigation, Case No. 4:22-md-03047, 702 F. Supp. 3d 809, United States District Court for the Northern District of California, November 14, 2023')
s('2019-07-31', 'c:2', 'appeals', 'feeds', 'injury', 'Force v. Facebook, Inc.', 'Dismissal stands',
  'The early ruling that protected a recommendation algorithm',
  'Victims of attacks said that Facebook’s algorithm helped a terrorist group find an audience. The court said that matching posts with people who may like them does not make Facebook the author. Other courts have argued about this answer ever since.',
  'Force v. Facebook, Inc., No. 18-397, 934 F.3d 53, United States Court of Appeals for the Second Circuit, July 31, 2019')
s('2025-09-09', 'c:9', 'appeals', 'feeds', 'public', 'NetChoice, LLC v. Bonta', 'Most of the law stands',
  'Some feeds may be speech and some may not. It depends on the algorithm',
  'A trade group of internet companies challenged California’s limits on personalized feeds for minors. The court said that each algorithm must be looked at by itself, and that the group had not brought enough facts. It blocked only the rule about showing “like” counts.',
  'NetChoice, LLC v. Bonta, No. 25-146, 152 F.4th 1002, United States Court of Appeals for the Ninth Circuit, September 9, 2025')
s('2025-02-04', 'c:4', 'appeals', 'feeds', 'injury', 'M.P. v. Meta Platforms Inc.', 'Dismissal stands',
  'Calling an algorithm a defective product does not get around the law that protects websites',
  'The daughter of a man killed in a church shooting said that Facebook’s algorithm had pushed the killer toward extremist groups. The court held that sorting and recommending posts is part of publishing them, so the protection applies.',
  'M.P. v. Meta Platforms Inc., No. 23-1880, 127 F.4th 516, United States Court of Appeals for the Fourth Circuit, February 4, 2025')
s('2024-07-01', 'us', 'us', 'feeds', 'public', 'Moody v. NetChoice, LLC', 'Sent back',
  'The Supreme Court leaves open whether a feed run only by an algorithm is speech',
  'Florida and Texas limited how large sites may sort and remove posts. The court sent both cases back for a fuller look. It did not decide about feeds that only follow a user’s behavior, and one justice asked what happens when AI makes the choice.',
  'Moody v. NetChoice, LLC, Nos. 22-277 and 22-555, 603 U.S. 707, Supreme Court of the United States, July 1, 2024')
s('2023-05-18', 'us', 'us', 'feeds', 'injury', 'Twitter, Inc. v. Taamneh', 'Claim rejected',
  'A neutral recommendation algorithm is not help for a crime, the Supreme Court says',
  'The family of an attack victim said that Twitter, Google and Facebook had helped terrorists through recommendations. The court said that an algorithm that treats all content alike is only part of the machinery, and that this alone is not active help.',
  'Twitter, Inc. v. Taamneh, No. 21-1496, 598 U.S. 471, Supreme Court of the United States, May 18, 2023')
s('2019-02-08', 'c:7', 'appeals', 'claims', 'business', 'Patel v. Zillow, Inc.', 'Zillow wins',
  'A computer’s guess at a home price is an opinion, not a false statement',
  'Illinois homeowners said that Zillow’s automated “Zestimate” was wrong and made their homes hard to sell. The court said that a number labeled as an estimate does not mislead anyone. Whether such software needs an appraiser’s license was not decided.',
  'Patel v. Zillow, Inc., No. 18-2130, 915 F.3d 446, United States Court of Appeals for the Seventh Circuit, February 8, 2019')
s('2015-10-16', 'c:2', 'appeals', 'owner', 'copyright', 'Authors Guild v. Google, Inc.', 'Google wins',
  'The book-scanning case that AI companies rely on today',
  'Google scanned millions of books without permission so that people could search them and see short pieces. The court called this fair use, because search is a new purpose and the short pieces do not replace the book. Courts now ask whether AI training is similar.',
  'Authors Guild v. Google, Inc., No. 13-4829-cv, 804 F.3d 202, United States Court of Appeals for the Second Circuit, October 16, 2015')
s('2014-06-10', 'c:2', 'appeals', 'owner', 'copyright', 'Authors Guild, Inc. v. HathiTrust', 'Libraries win',
  'Copying whole books to make them searchable was fair use',
  'University libraries kept digital copies of books so that anyone could find which pages hold a word, without showing the text. The court allowed it. Judges still look back to this ruling when a computer, not a person, reads a work.',
  'Authors Guild, Inc. v. HathiTrust, No. 12-4547-cv, 755 F.3d 87, United States Court of Appeals for the Second Circuit, June 10, 2014')
s('2018-04-23', 'c:9', 'appeals', 'owner', 'copyright', 'Naruto v. Slater', 'Case dismissed',
  'A monkey that took its own picture cannot sue over copyright',
  'The ruling in the “monkey selfie” case says that the copyright law does not let animals go to court. It comes up whenever people ask whether something other than a human, such as AI, can hold a copyright.',
  'Naruto v. Slater, No. 16-15469, 888 F.3d 418, United States Court of Appeals for the Ninth Circuit, April 23, 2018')
s('2021-04-05', 'us', 'us', 'owner', 'copyright', 'Google LLC v. Oracle America, Inc.', 'Google wins',
  'The Supreme Court allows copying of code to build something new',
  'Google copied about 11,500 lines from Java so that programmers could write for Android. The court called it fair use, because Google took what it needed to let people use their skills in a new system. The ruling is often cited in AI copyright cases.',
  'Google LLC v. Oracle America, Inc., No. 18-956, 593 U.S. 1, Supreme Court of the United States, April 5, 2021')
s('2025-07-23', 'AL', 'trial', 'filing', 'public', 'Johnson v. Dunn', 'Lawyers removed',
  'An Alabama judge says that fines are not enough, and takes three lawyers off the case',
  'One lawyer used ChatGPT to find cases and did not check them. They did not exist. The judge publicly reprimanded three lawyers, removed them from the case and told them to show the order to the clients, opponents and judges in all their open cases. The law firm itself was not punished.',
  'Johnson v. Dunn, Case No. 2:21-cv-01701-AMM, 792 F. Supp. 3d 1241, United States District Court for the Northern District of Alabama, July 23, 2025')
s('2021-09-21', 'c:9', 'appeals', 'justice', 'criminal', 'United States v. Wilson', 'Conviction undone',
  'A computer match does not replace a human look, the western appeals court says',
  'Google’s software reported four files in an email. Nobody at Google had opened them, but police did, without a warrant. The court said that this went further than Google had gone, and undid the conviction.',
  'United States v. Wilson, No. 18-50440, 13 F.4th 961, United States Court of Appeals for the Ninth Circuit, September 21, 2021')
s('2020-12-03', 'c:6', 'appeals', 'justice', 'criminal', 'United States v. Miller (Google file matching)', 'Conviction stands',
  'Google may scan email with software, because the Constitution limits the government, not companies',
  'Software matched two files to known illegal images, and police opened them without a warrant. The court allowed it: the match was almost certain to be right, and nobody had challenged how reliable it is.',
  'United States v. Miller, No. 18-5578, 982 F.3d 412, United States Court of Appeals for the Sixth Circuit, December 3, 2020')
s('2018-08-17', 'c:5', 'appeals', 'justice', 'criminal', 'United States v. Reddick', 'Evidence allowed',
  'An automated match by Microsoft was enough for police to open the file',
  'Microsoft’s PhotoDNA software compared uploaded files with known illegal images and reported the matches. A detective opened only those files. The court said that this told police nothing that the match had not already told them.',
  'United States v. Reddick, No. 17-41116, 900 F.3d 636, United States Court of Appeals for the Fifth Circuit, August 17, 2018')
s('2016-08-05', 'c:10', 'appeals', 'justice', 'criminal', 'United States v. Ackerman', 'Sent back',
  'A match on one picture does not open the whole email',
  'AOL’s filter caught one image, and a national child protection center then opened the entire email. The court said that the center acts for the government and that opening the email was a search. Other questions went back to the trial judge.',
  'United States v. Ackerman, No. 14-3265, 831 F.3d 1292, United States Court of Appeals for the Tenth Circuit, August 5, 2016')
s('2015-06-18', 'c:9', 'appeals', 'evidence', 'criminal', 'United States v. Lizarraga-Tirado', 'Evidence allowed',
  'What a machine says by itself is not hearsay',
  'Google Earth placed a marker on a map from location numbers, with no person deciding where. The court said that the rule against secondhand statements covers people, not programs. Whether the machine is right is a separate question. Lawyers now cite this for AI output.',
  'United States v. Lizarraga-Tirado, No. 13-10530, 789 F.3d 1107, United States Court of Appeals for the Ninth Circuit, June 18, 2015')
s('2020-04-16', 's:MA', 'high', 'justice', 'criminal', 'Commonwealth v. McCarthy', 'Evidence allowed',
  'Four cameras on two bridges are not too many. A larger network might be',
  'Plate readers recorded each trip of a suspect over the Cape Cod bridges. The Massachusetts court said that so few cameras show too little to need a warrant, but warned that enough of them could reveal a whole life.',
  'Commonwealth v. McCarthy, No. SJC-12750, 484 Mass. 493, 142 N.E.3d 1090, Supreme Judicial Court of Massachusetts, April 16, 2020')
s('2020-10-22', 's:VA', 'high', 'justice', 'privacy', 'Neal v. Fairfax County Police Department', 'Police won',
  'Virginia police may keep license plate records of drivers who did nothing',
  'A driver asked the court to stop police from storing every plate their cameras read. A judge had agreed. The state’s highest court reversed: the state’s data law covers records about a person, and the plate system alone does not name anyone.',
  'Neal v. Fairfax County Police Department, Record Nos. 191127 and 191129, 299 Va. 253, 849 S.E.2d 123, Supreme Court of Virginia, October 22, 2020')
s('2021-06-24', 'c:4', 'appeals', 'justice', 'privacy', 'Leaders of a Beautiful Struggle v. Baltimore Police Department', 'Program unlawful',
  'Filming a whole city from the air needs a warrant',
  'Planes recorded the movements of people across Baltimore so that police could trace anyone back in time. The full court ruled for community activists: looking into such records is a search, and doing it without a warrant breaks the Constitution.',
  'Leaders of a Beautiful Struggle v. Baltimore Police Department, No. 20-1495, 2 F.4th 330, United States Court of Appeals for the Fourth Circuit (full court), June 24, 2021')
s('2016-03-31', 'NY', 'trial', 'price', 'business', 'Meyer v. Kalanick', 'Goes ahead',
  'An early test: can a pricing algorithm be a price-fixing deal?',
  'A rider said that Uber’s drivers all agreed to one price because the same algorithm set it. Uber’s founder asked the judge to end the case. The judge refused and let it go on, without deciding whether the claim was true.',
  'Meyer v. Kalanick, Case No. 1:15-cv-09796, 174 F. Supp. 3d 817, United States District Court for the Southern District of New York, March 31, 2016')
s('2024-02-16', 'MA', 'trial', 'decide', 'work', 'Baker v. CVS Health Corp.', 'Goes ahead',
  'A job applicant says that an AI video interview was a hidden lie detector test',
  'Software studied the face, eyes and voice of job applicants and gave CVS a score, which also touched on honesty. Massachusetts requires a notice about lie detectors on every job application. The judge let the claim over the missing notice go forward and did not decide what the interview was.',
  'Baker v. CVS Health Corp., Case No. 1:23-cv-11483, 717 F. Supp. 3d 188, United States District Court for the District of Massachusetts, February 16, 2024')
s('2016-05-10', 's:NY', 'trial', 'decide', 'work', 'Matter of Lederman v. King', 'Score thrown out',
  'A teacher beat the formula that called her “ineffective”',
  'A computer model gave a New York teacher 14 points one year and 1 point the next, although her students did about as well. Nobody could explain the fall. The judge called the score arbitrary and threw it out.',
  'Matter of Lederman v. King, 54 Misc. 3d 886, 2016 NY Slip Op 26416, Supreme Court of New York, Albany County, May 10, 2016')
s('2022-07-26', 's:MI', 'high', 'decide', 'public', 'Bauserman v. Unemployment Insurance Agency', 'Claim may go on',
  'People accused of fraud by a computer may ask the state of Michigan for money',
  'An automated system called MiDAS accused people of cheating on unemployment benefits and took their money, they say without proper notice. The state’s highest court held that they may claim damages under the state constitution.',
  'Bauserman v. Unemployment Insurance Agency, No. 160813, 509 Mich. 673, 983 N.W.2d 855, Supreme Court of Michigan, July 26, 2022')
s('2015-07-07', 'c:11', 'appeals', 'decide', 'work', 'Cook v. Bennett', 'State won',
  'Florida could grade teachers on students they never taught',
  'A formula used test scores in English and math to rate teachers, even those of other subjects. The court did not call the method good. It said that the Constitution asks only for a reasonable link to better teaching, and that there was one.',
  'Cook v. Bennett, No. 14-12506, 792 F.3d 1294, United States Court of Appeals for the Eleventh Circuit, July 7, 2015')
s('2024-06-17', 'c:9', 'appeals', 'evidence', 'privacy', 'Zellmer v. Meta Platforms, Inc.', 'Meta won',
  'Numbers made from a face are not biometric data if they cannot identify anyone',
  'Facebook’s software briefly turned the faces of people without an account into numbers, then deleted them. The court said that Illinois’s biometric law does not cover numbers that nobody can trace back to a person.',
  'Zellmer v. Meta Platforms, Inc., No. 22-16925, 104 F.4th 1117, United States Court of Appeals for the Ninth Circuit, June 17, 2024')
s('2017-02-27', 'IL', 'trial', 'evidence', 'privacy', 'Rivera v. Google Inc.', 'Goes ahead',
  'A face map made from a photo is covered by Illinois’s biometric law, a judge says',
  'Google Photos scanned pictures and built a template of each face. Google said that the law covers only scans of a live person. The judge disagreed and refused to dismiss the case. It was an early step toward many later cases about face data.',
  'Rivera v. Google Inc., Case No. 1:16-cv-02714, 238 F. Supp. 3d 1088, United States District Court for the Northern District of Illinois, February 27, 2017')
s('2020-05-06', 'CA', 'trial', 'listen', 'privacy', 'In re Google Assistant Privacy Litigation', 'Partly goes ahead',
  'When a voice assistant wakes up by mistake, is that recording?',
  'Users said that Google’s assistant heard a wake word that nobody had said and recorded private talk. The judge let the claim about passing on recordings go forward and sent most others back to be written better.',
  'In re Google Assistant Privacy Litigation, Case No. 5:19-cv-04286, 457 F. Supp. 3d 797, United States District Court for the Northern District of California, May 6, 2020')
s('2016-09-13', 'WV', 'trial', 'decide', 'public', 'Michael T. v. Bowling', 'Budgets restored',
  'A secret formula cut care budgets in West Virginia, and a judge stopped it',
  'A contractor’s algorithm set yearly care budgets for people with disabilities, and how it worked was not public. The judge said that this made wrong results hard to catch, and ordered the state to restore earlier budgets for the people who sued while the case went on. The state later replaced the system.',
  'Michael T. v. Bowling, Case No. 2:15-cv-09655, United States District Court for the Southern District of West Virginia, September 13, 2016')
s('2022-10-17', 'WA', 'trial', 'evidence', 'privacy', 'Vance v. Microsoft Corp.', 'Microsoft won',
  'Microsoft wins over a million faces collected to make face software fairer',
  'IBM built a set of a million online photos so that face recognition would work equally well for everyone. Illinois residents in the photos sued Microsoft for downloading it. The judge said that Illinois’s law did not reach what Microsoft did outside Illinois.',
  'Vance v. Microsoft Corp., Case No. 2:20-cv-01082, 2022 WL 9983979, United States District Court for the Western District of Washington, October 17, 2022')
s('2024-12-05', 'CA', 'trial', 'evidence', 'privacy', 'Vance v. Google LLC', 'Partly goes ahead',
  'The same face photos, a different result for Google',
  'Google also obtained the set of a million faces to improve its products. The judge ended the claim that Google had profited from face data, but let the claim go on that it had collected such data without consent.',
  'Vance v. Google LLC, Case No. 5:20-cv-04696-BLF, United States District Court for the Northern District of California, December 5, 2024')
s('2015-01-09', 's:CA', 'sapp', 'justice', 'criminal', 'People v. Superior Court (Chubbs)', 'Code stays secret',
  'The maker of DNA software did not have to show its code to the defense',
  'A man accused in a 1977 killing wanted to see how TrueAllele reaches its numbers. A trial judge had agreed. The appeals court reversed: the code is a trade secret, and the defense had not shown why it needed it. A New Jersey court later ruled the other way.',
  'People v. Superior Court (Chubbs), No. B258569, 2015 WL 139069, Court of Appeal of California, Second Appellate District, Division Four, January 9, 2015 (unpublished)')
s('2019-06-11', 'NJ', 'trial', 'justice', 'injury', 'Rodgers v. Laura and John Arnold Foundation', 'Case dismissed',
  'A risk score is advice, not a product, so its maker was not liable for a killing',
  'A man released after a low risk score was accused of murder three days later. The victim’s mother sued the foundation that designed the score. The judge said that product law covers things, not information that helps a judge to decide.',
  'Rodgers v. Laura and John Arnold Foundation, Case No. 1:17-cv-05556, United States District Court for the District of New Jersey, June 11, 2019')
s('2024-08-30', 'DC', 'trial', 'filing', 'criminal', 'United States v. Michel', 'No new trial',
  'A lawyer used AI for a closing argument, and that did not win a new trial',
  'The musician Pras Michel, convicted in 2023, said that his lawyer let an AI program write part of the closing. The program even credited him with another artist’s song. The judge found that part of the speech did come from AI, but that it had not changed the verdict.',
  'United States v. Michel, Case No. 1:19-cr-00148, United States District Court for the District of Columbia, August 30, 2024')
s('2019-01-25', 's:IL', 'high', 'evidence', 'privacy', 'Rosenbach v. Six Flags Entertainment Corp.', 'Family won',
  'Taking a fingerprint without consent is enough to sue in Illinois, with no other harm',
  'A theme park scanned a 14-year-old’s thumb for a season pass and did not get written consent. The court said that breaking the biometric law is the harm. Many later cases over face recognition rest on this ruling.',
  'Rosenbach v. Six Flags Entertainment Corp., No. 123186, 2019 IL 123186, Supreme Court of Illinois, January 25, 2019')
s('2023-02-17', 's:IL', 'high', 'evidence', 'privacy', 'Cothron v. White Castle System, Inc.', 'Worker won',
  'Each scan counts: why biometric cases in Illinois became so expensive',
  'White Castle workers scanned a finger to open their pay stubs and computers. The court said that every scan without consent is a new violation, not only the first one. It asked lawmakers to look again at how large the damages can become.',
  'Cothron v. White Castle System, Inc., No. 128004, 2023 IL 128004, Supreme Court of Illinois, February 17, 2023')
s('2016-02-17', 'TN', 'trial', 'decide', 'work', 'Trout v. Knox County Board of Education', 'Case dismissed',
  'A statistical score cost Tennessee teachers a bonus, and the judge let it stand',
  'Two teachers said that a formula built on test scores was too unreliable to decide their pay. The judge said that their criticism was not unfounded, but that the Constitution allows an imperfect method with a reasonable purpose.',
  'Trout v. Knox County Board of Education, Case No. 3:14-cv-49, 163 F. Supp. 3d 492, United States District Court for the Eastern District of Tennessee, February 17, 2016')
s('2016-03-10', 's:NY', 'trial', 'justice', 'criminal', 'People v. Bullard-Daniel', 'Software accepted',
  'One of the early New York rulings that let a jury hear DNA software',
  'STRmix takes a mix of DNA from several people apart and says how likely it is that one of them is the accused. A county judge near Niagara Falls found that scientists generally accept it and allowed the result.',
  'People v. Bullard-Daniel, 54 Misc. 3d 177, 42 N.Y.S.3d 714, County Court of New York, Niagara County, March 10, 2016')
s('2024-10-22', 's:PA', 'sapp', 'justice', 'criminal', 'Commonwealth v. Skundrich', 'Sent back for a hearing',
  'Did a lawyer do enough to question DNA software? Pennsylvania judges want an answer',
  'A man convicted with the help of TrueAllele said that his lawyer should have challenged it better. The appeals court ordered a hearing on why the lawyer acted as he did. It did not say that the software was wrong, and the conviction stands for now.',
  'Commonwealth v. Skundrich, No. 1246 WDA 2023, Superior Court of Pennsylvania, October 22, 2024 (non-precedential)')
s('2020-01-06', 'MN', 'trial', 'justice', 'criminal', 'United States v. Lewis', 'Half allowed',
  'DNA software could point to the accused, but not clear the police',
  'STRmix tied the accused to DNA on a gun and also said that none of it came from the officers. The court held that the first result may go to a jury, and the second may not. A tool can be good for one question and not for another.',
  'United States v. Lewis, Case No. 0:18-cr-00194, 442 F. Supp. 3d 1122, United States District Court for the District of Minnesota, January 6, 2020 (magistrate judge’s recommendation), adopted March 3, 2020')
s('2024-10-15', 'c:2', 'appeals', 'justice', 'criminal', 'United States v. Green', 'Conviction stands',
  'No special hearing was needed before a jury heard DNA software',
  'The accused wanted a hearing on whether STRmix is reliable. The trial judge said no and let the jury hear the result. The appeals court saw no mistake in this case. Another appeals court had just asked for more care with the same software.',
  'United States v. Green, No. 22-3217, 2024 WL 4488577, United States Court of Appeals for the Second Circuit, October 15, 2024 (unpublished)')
s('2020-06-16', 'NE', 'trial', 'justice', 'criminal', 'United States v. Washington', 'Software accepted',
  'In Nebraska, doubts about DNA software are for the jury to weigh',
  'The FBI used STRmix to compare DNA with the accused. The judge let the evidence in. Worries about how the samples were handled could be raised by questioning the witness at trial.',
  'United States v. Washington, Case No. 8:19-cr-00299, 2020 WL 3265142, United States District Court for the District of Nebraska, June 16, 2020')
s('2023-06-07', 's:IL', 'sapp', 'justice', 'criminal', 'People v. Jones', 'Records must be shown',
  'The maker of a gunshot detector must open its records to the defense in Illinois',
  'ShotSpotter’s software decides whether a bang is a gunshot, and then people check. The defense asked for records about the alert and the system, and the company refused. The appeals court upheld the order to hand them over but canceled the $50 fine.',
  'People v. Jones, No. 1-22-1311, 2023 IL App (1st) 221311, 220 N.E.3d 475, Appellate Court of Illinois, First District, June 7, 2023')
s('2026-07-01', 's:SC', 'sapp', 'justice', 'criminal', 'State v. Faile', 'Conviction stands',
  'Two camera pictures of a car are like a look at vehicle records, South Carolina judges say',
  'Police searched the Flock camera database without a warrant and found two pictures taken one day apart. The court said that this is far from following someone for months by phone, and upheld the conviction on these facts.',
  'State v. Faile, Opinion No. 2026-UP-323, Appellate Case No. 2023-001055, Court of Appeals of South Carolina, July 1, 2026 (unpublished)')
s('2020-03-25', 's:TX', 'sapp', 'justice', 'criminal', 'Uhunmwangho v. State', 'Conviction stands',
  'In Texas, one picture from a plate reader needed no warrant',
  'After a traffic stop, police looked up the car in a license plate database and found a single picture from a highway. The court said that one picture on a public road is very different from months of phone location records.',
  'Uhunmwangho v. State, No. 09-19-00119-CR, Court of Appeals of Texas, Ninth District (Beaumont), March 25, 2020 (unpublished)')
s('2024-02-05', 'NC', 'trial', 'justice', 'criminal', 'United States v. Lowers', 'Evidence allowed',
  'A North Carolina judge accepts Google’s automated file matching',
  'Google’s system gives each known illegal image a digital fingerprint and flags any new file with the same one. An officer opened the flagged files without a warrant. The judge found several separate reasons to allow it.',
  'United States v. Lowers, Case No. 5:22-cr-00178, 715 F. Supp. 3d 741, United States District Court for the Eastern District of North Carolina, February 5, 2024')
s('2026-01-20', 'NV', 'trial', 'filing', 'immigration', 'Lu v. U.S. Citizenship and Immigration Services', 'Request denied',
  'Questions and answers pasted from a chatbot are not a legal argument',
  'Two people without a lawyer asked a Nevada judge to change a decision. Their paper was a copy of a talk with an AI tool. The judge refused: whoever signs a paper must stand behind it, and they had only repeated what the tool said.',
  'Lu v. United States Citizenship and Immigration Services, Case No. 2:25-cv-01581-CDS-BNW, United States District Court for the District of Nevada, January 20, 2026')
s('2024-05-28', 'IL', 'trial', 'evidence', 'privacy', 'Davis v. e.l.f. Cosmetics, Inc.', 'Partly goes ahead',
  'Trying on makeup with a phone camera can be a face scan',
  'The e.l.f. website shows how makeup looks on a shopper’s own face. The judge said that placing it there means reading the shape of the face, and let the claim go on that the company needed written consent. Two other claims were dismissed.',
  'Davis v. e.l.f. Cosmetics, Inc., Case No. 1:22-cv-05069, 2024 WL 2722663, United States District Court for the Northern District of Illinois, May 28, 2024')
s('2023-02-10', 'IL', 'trial', 'evidence', 'privacy', 'Warmack-Stillwell v. Christian Dior, Inc.', 'Dior won',
  'Trying on sunglasses online counts as health care, so the face scan law does not apply',
  'Dior’s website scanned faces to show sunglasses on them. Illinois’s biometric law has an exception for patients in health care. The judge held that it covers eyewear, even designer sunglasses. With makeup, another judge later decided otherwise.',
  'Warmack-Stillwell v. Christian Dior, Inc., Case No. 1:22-cv-04633, 655 F. Supp. 3d 742, United States District Court for the Northern District of Illinois, February 10, 2023')
s('2020-03-25', 'IL', 'trial', 'evidence', 'privacy', 'Vo v. VSP Retail Development Holding, Inc.', 'Case dismissed',
  'An early ruling let online eyeglass shops scan faces',
  'A shopper objected that a virtual try-on tool had scanned her face without consent. The judge said that fitting glasses is part of eye care, which the Illinois biometric law leaves out, and that rewriting the claim would not help.',
  'Vo v. VSP Retail Development Holding, Inc., Case No. 1:19-cv-07187, 2020 WL 1445605, United States District Court for the Northern District of Illinois, March 25, 2020')
s('2023-02-03', 'CA', 'trial', 'listen', 'privacy', 'Balanzar v. Fidelity Brokerage Services, LLC', 'Dismissed, may try again',
  'Checking a caller’s voice is a password, not a lie detector',
  'Fidelity recognizes customers by their voice. A caller said that this broke a California law against secretly testing voices for lies. The judge disagreed: the software asks who is speaking, not whether they tell the truth.',
  'Balanzar v. Fidelity Brokerage Services, LLC, Case No. 3:22-cv-01372-GPC, 654 F. Supp. 3d 1075, United States District Court for the Southern District of California, February 3, 2023')
s('2023-09-05', 'IL', 'trial', 'work', 'privacy', 'Robinson v. Lake Ventures LLC', 'Goes ahead',
  'Warehouse workers who talk to a computer may have given it a voiceprint',
  'Workers at a grocery company read words aloud so that software could learn their voices and take spoken orders. The judge let the case go on: a template that recognizes one worker’s voice may need written consent in Illinois.',
  'Robinson v. Lake Ventures LLC, Case No. 1:22-cv-06541, 2023 WL 5720873, United States District Court for the Northern District of Illinois, September 5, 2023')
s('2026-09-15', 'CA', 'trial', 'listen', 'privacy', 'Robinson v. Meta Platforms, Inc.', 'Case dismissed',
  'A user who agreed to Meta’s terms could not sue over voiceprints',
  'A man said that Facebook and Messenger used voice recordings to recognize people and choose what to show them. The judge said that he had agreed to this use of his data, and ended the case without another try.',
  'Robinson v. Meta Platforms, Inc., Case No. 3:26-cv-01616-CRB, United States District Court for the Northern District of California, September 15, 2026')
s('2024-03-21', 'CA', 'trial', 'listen', 'privacy', 'Rodriguez v. Ford Motor Co.', 'Dismissed, may try again',
  'Ford wins the first round over an outside company that reads its website chats',
  'Messages to Ford’s chat went through the server of a software company that made live transcripts and studied them. A customer called this wiretapping. The judge said that Ford cannot spy on its own conversation and asked for more facts about the software company.',
  'Rodriguez v. Ford Motor Co., Case No. 3:23-cv-00598-RBM-JLB, 722 F. Supp. 3d 1104, United States District Court for the Southern District of California, March 21, 2024')
s('2026-05-06', 'WA', 'trial', 'claims', 'business', 'Waterford Township General Employees Retirement System v. Monolithic Power Systems, Inc.', 'Mostly goes ahead',
  'Investors may sue a maker of power chips for AI over what it told them',
  'Monolithic Power sells chips that feed power to AI computers. Investors say that it hid quality problems with the chips it sold to Nvidia. The judge dropped only the claims over general praise, such as “best solution,” and let the rest go on.',
  'Waterford Township General Employees Retirement System v. Monolithic Power Systems, Inc., Case No. 2:25-cv-00220-JLR, United States District Court for the Western District of Washington, May 6, 2026')
s('2022-08-12', 'TX', 'trial', 'claims', 'business', 'Highline Innovation Investments Partnership, LLC v. Biolert, Ltd.', 'Goes ahead',
  'An investor says that the “AI” in a medical app was not there',
  'Biolert told investors that its seizure alarm learned from its users with AI. An investor put in money and later said that this was untrue. The judge refused to end the case against three people behind the company. Nothing has been proved yet.',
  'Highline Innovation Investments Partnership, LLC v. Biolert, Ltd., Case No. 4:21-cv-00615, 2022 WL 3354775, United States District Court for the Eastern District of Texas, August 12, 2022')
s('2022-12-07', 'WA', 'trial', 'claims', 'business', 'Jaeger v. Zillow Group, Inc.', 'Mostly goes ahead',
  'Zillow praised its home-buying algorithm while people changed its prices by hand, investors say',
  'Zillow bought homes at prices that it said came from better and better software. Investors say that staff quietly raised the offers by hand. The judge let most of the case go on.',
  'Jaeger v. Zillow Group, Inc., Case No. 2:21-cv-01551-TSZ, 644 F. Supp. 3d 857, United States District Court for the Western District of Washington, December 7, 2022')
s('2026-12-14', 'x', 'trial', 'harm', 'injury', 'In re Grok Artificial Intelligence Sexual Exploitation Litigation', 'Cases joined',
  'Lawsuits over sexual images made by Grok go to one judge in Arkansas',
  'People across the country say that xAI’s Grok made sexual images of them. A panel of judges sent the cases to one court so that the early steps happen once, and left one case out. Nobody has decided whether the company is responsible.',
  'In re X.AI/Grok Artificial Intelligence Minor Sexual Exploitation Litigation, MDL No. 3205, United States Judicial Panel on Multidistrict Litigation, December 14, 2026')
s('2026-10-02', 'CA', 'trial', 'owner', 'copyright', 'Beaulier v. Roblox Corp.', 'Dismissed, may try again',
  'Artists could not yet show that Roblox removed their names from AI training data',
  'A 3D artist says that Roblox stripped the copyright information from works before it used them to train AI. The judge wanted more facts and gave the artist another chance to write the claim.',
  'Beaulier v. Roblox Corp., Case No. 3:26-cv-02642-BLF, United States District Court for the Northern District of California, October 2, 2026')
s('2025-10-08', 'NY', 'trial', 'price', 'public', 'National Retail Federation v. James', 'Law stands',
  'New York stores must say when an algorithm used your data to set the price',
  'The law requires this sentence next to the price: “This price was set by an algorithm using your personal data.” Retailers said that it forces them to speak. The judge called it a plain fact that shoppers may want to know, and dismissed the case. The retailers have appealed.',
  'National Retail Federation v. James, Case No. 1:25-cv-05500, 806 F. Supp. 3d 427, United States District Court for the Southern District of New York, October 8, 2025')
s('2020-06-01', 'DC', 'trial', 'company', 'public', 'Electronic Privacy Information Center v. National Security Commission on Artificial Intelligence', 'Meetings opened',
  'The national commission on AI had to open its meetings to the public',
  'A federal commission advised the government on AI. A privacy group sued and said that it worked behind closed doors. The judge held that the law on open advisory groups applied, and ordered notice of meetings, open doors and access to records.',
  'Electronic Privacy Information Center v. National Security Commission on Artificial Intelligence, Case No. 1:19-cv-02906 (TNM), 466 F. Supp. 3d 100, United States District Court for the District of Columbia, June 1, 2020')
s('1992-02-24', 'DC', 'trial', 'decide', 'public', 'Don Ray Drive-A-Way Co. v. Skinner', 'Algorithm must be shown',
  'Already in 1992, a judge told the government to show its algorithm',
  'A computer gave trucking companies a safety rating from 75 answers, and the agency would not say how much each answer counted. A company that got a rating asked to see the formula. The judge ordered the agency to hand over the papers about it.',
  'Don Ray Drive-A-Way Co. of California, Inc. v. Skinner, Civil Action No. 91-1720, 785 F. Supp. 198, United States District Court for the District of Columbia, February 24, 1992')
s('2026-10-16', 'PR', 'trial', 'filing', 'business', 'In re Meana Alvarez', 'No penalty this time',
  'A Puerto Rico judge asks a lawyer to check AI work, and lets the mistakes go once',
  'A lawyer’s papers had incomplete citations and named cases for points that they do not support. The cases were real, and the lawyer fixed the papers quickly. The judge said that using AI is not the problem. Not checking it is.',
  'In re Meana Alvarez, Case No. 24-03568 (ESL), United States Bankruptcy Court for the District of Puerto Rico, October 16, 2026')
s('2026-10-01', 's:AR', 'high', 'filing', 'public', 'Simpson v. Porter', 'Must explain',
  'Arkansas’s highest court could not find a case that was cited to it',
  'The judges looked for a case named in a paper and found nothing. They suspected that AI had made it up, and ordered Simpson, who had no lawyer, to produce the case or explain why there should be no penalty. What came next is not part of this ruling.',
  'Simpson v. Porter, No. CV-26-356, 2026 Ark. 127, Supreme Court of Arkansas, October 1, 2026')
s('2026-12-23', 'ID', 'trial', 'filing', 'public', 'Danner v. Nez Perce County', 'Case dismissed',
  'AI wrote a terrible injury into an Idaho court complaint, and the next version told another story',
  'A complaint about care in a county jail said that a woman had gouged out her own eyes. The judge followed a link in the paper and saw that an AI tool had written this. The corrected complaint did not repeat it. The judge warned that everyone must check what AI writes. The case was dismissed for other reasons and may be filed again.',
  'Danner v. Nez Perce County, Case No. 3:26-cv-00083-AKB, United States District Court for the District of Idaho, December 23, 2026')
s('2025-11-17', 'SD', 'trial', 'filing', 'business', 'Mattson v. Rosebud Electric Cooperative', 'Case dismissed',
  'In South Dakota, people who fixed their AI mistakes were not punished',
  'Two people without a lawyer filed a paper with wrong citations, and its style looked like AI. They corrected it after the other side pointed this out. The judge did not punish them but reminded them of the rules. They lost the case on other grounds.',
  'Mattson v. Rosebud Electric Cooperative, Case No. 3:25-cv-03008-RAL, United States District Court for the District of South Dakota, November 17, 2025')
s('2019-03-22', 'CA', 'trial', 'secrets', 'business', 'WeRide Corp. v. Huang', 'Use forbidden',
  'A self-driving car company stops its former chief executive from using its code',
  'WeRide said that its former head left and helped a rival that soon showed suspiciously similar skills. The judge ordered him and the rival companies not to use or pass on WeRide’s source code while the case went on.',
  'WeRide Corp. v. Kun Huang, Case No. 5:18-cv-07233-EJD, 379 F. Supp. 3d 834, United States District Court for the Northern District of California, March 22, 2019')
s('2025-11-05', 'x', 'trial', 'names', 'business', 'In re Municipal Parking Services, Inc.', 'Name refused',
  'PARKAI is refused because the owner did not fully answer questions about the product and its AI',
  'A parking company wanted to register the name PARKAI. The trademark office asked about the product, including what part AI plays in it, and did not get full answers. The appeal board said that this alone is enough to refuse.',
  'In re Municipal Parking Services, Inc., Serial No. 98187940, United States Patent and Trademark Office, Trademark Trial and Appeal Board, November 5, 2025 (not a precedent)')
s('2026-02-06', 'NY', 'trial', 'chats', 'copyright', 'In re OpenAI (deleted book data)', 'OpenAI won this point',
  'OpenAI may keep its lawyers’ messages about deleted book data private',
  'OpenAI said that it deleted two sets of books because it no longer used them. In November 2025 a magistrate judge ordered it to hand over messages with its lawyers about this. The district judge set that order aside: giving the reason did not reveal any legal advice, so the messages stay protected.',
  'In re OpenAI, Inc. Copyright Infringement Litigation, Case No. 1:25-md-03143, United States District Court for the Southern District of New York, February 6, 2026 (setting aside the order of November 24, 2025)')
s('2026-09-10', 'CA', 'trial', 'chats', 'copyright', 'Chicken Soup for the Soul, LLC v. Meta Platforms Inc.', 'Request denied',
  'OpenAI and Anthropic need not give evidence in the publisher’s case against Meta',
  'The owner of Chicken Soup for the Soul wanted to show that AI models can write books that compete with human ones. It asked two other AI companies for their records. The judge said no.',
  'Chicken Soup for the Soul, LLC v. Meta Platforms Inc., Case No. 3:26-cv-02333-VC, United States District Court for the Northern District of California, September 10, 2026')
s('2026-07-14', 's:CA', 'sapp', 'harm', 'injury', 'Wilkins v. Cruise, LLC', 'No jury trial',
  'A passenger hurt in a robotaxi must go to private arbitration',
  'The passenger had accepted terms in the ride app that send disputes to a private judge. A trial judge had let the case stay in court. The appeals court reversed. How the injury happened was not discussed.',
  'Wilkins v. Cruise, LLC, No. A173832, Court of Appeal of California, First Appellate District, Division One, July 14, 2026')
s('2013-07-23', 'CA', 'trial', 'claims', 'business', 'In re iPhone 4S Consumer Litigation', 'Dismissed, may try again',
  'In 2013, buyers sued because Siri did not work as in the advertisements',
  'Customers said that Apple’s first voice assistant could not do what television showed. The judge dismissed the case because they had not said clearly enough which statements were false. Courts ask the same question about AI claims today.',
  'In re iPhone 4S Consumer Litigation, Case No. 4:12-cv-01127-CW, 2013 WL 3829653, United States District Court for the Northern District of California, July 23, 2013')
s('2026-07-31', 'CA', 'trial', 'listen', 'privacy', 'Porter v. Apple, Inc.', 'Dismissed, may try again',
  'A Siri user who left the big settlement has to start again',
  'A woman stayed out of a group settlement with Apple and sued alone, saying that Siri had recorded private talk at home by mistake. The judge found too few facts and let her write the claim again.',
  'Porter v. Apple, Inc., Case No. 4:25-cv-07836-JSW, United States District Court for the Northern District of California, July 31, 2026')
s('2026-08-07', 's:OH', 'high', 'center', 'public', 'State ex rel. McNamara-Smith v. Grube', 'Residents won',
  'Ohio residents may vote on a village’s data center plan',
  'A village agreed to explore helping a data center and called it an emergency, which would block a public vote. The state’s highest court said that the village had not explained the emergency well enough, and ordered the official to pass the petition on.',
  'State ex rel. McNamara-Smith v. Grube, No. 2026-0906, 2026-Ohio-3035, Supreme Court of Ohio, August 7, 2026')
s('2026-12-23', 's:VA', 'high', 'center', 'public', 'Retail Energy Advancement League v. State Corporation Commission', 'Rates approved',
  'Virginia may charge data centers and other heavy users a special power rate',
  'Data centers need so much electricity that the power company must spend billions. Regulators approved a separate rate for the largest users. A group called the Retail Energy Advancement League objected, and the state’s highest court upheld the rate.',
  'Retail Energy Advancement League v. State Corporation Commission, Record No. 260277, Supreme Court of Virginia, December 23, 2026')
s('2024-09-05', 'IL', 'trial', 'calls', 'privacy', 'Lewerentz v. 1411 State Parkway Condominium Association', 'Dismissed, may try again',
  'An emergency button in an elevator is not a robocaller',
  'A man kept getting calls in an artificial voice whenever someone pressed the help button in an elevator. He sued under the law against robocalls. The judge said that the claim does not fit that law and gave him a chance to rewrite it.',
  'Lewerentz v. 1411 State Parkway Condominium Association, Case No. 1:23-cv-01635, 748 F. Supp. 3d 582, United States District Court for the Northern District of Illinois, September 5, 2024')
s('2024-08-08', 'CA', 'trial', 'chats', 'copyright', 'Tremblay v. OpenAI, Inc.', 'Authors mostly won',
  'Authors must show the ChatGPT prompts that they relied on, but not the tests that failed',
  'Lawyers for book authors had tested ChatGPT before they sued. OpenAI wanted all the tests. The judge said that tests used in the complaint must be shown, with settings and answers. The rest is the lawyers’ private preparation.',
  'Tremblay v. OpenAI, Inc., Case No. 3:23-cv-03223-AMO, 2024 WL 3748003, United States District Court for the Northern District of California, August 8, 2024')
s('2026-11-23', 's:CA', 'sapp', 'evidence', 'business', 'Mendones v. Cushman & Wakefield, Inc.', 'Dismissal stays',
  'A California case that was thrown out over deepfake videos stays closed',
  'People without a lawyer filed videos as proof. The trial judge found that some were AI deepfakes and that a photo had been altered, and ended the case for good. One of them appealed and lost. The appeal judges left the order in place but did not review whether the penalty itself was right.',
  'Mendones v. Cushman & Wakefield, Inc., No. A175443, California Court of Appeal, First Appellate District, November 23, 2026, modified December 9, 2026 (not published)')
s('2026-11-02', 'WI', 'trial', 'justice', 'criminal', 'Negethon v. Brenna', 'Must give facts',
  'A prisoner who calls a risk score unfair must say what it got wrong',
  'A man in a Wisconsin prison said that the COMPAS risk tool used wrong information and profiled him. The judge found no facts to support this: he did not say which information was wrong or how it hurt him. He may file the complaint again with facts.',
  'Negethon v. Brenna, Case No. 2:26-cv-01404, United States District Court for the Eastern District of Wisconsin, November 2, 2026')
s('2026-12-04', 'NV', 'trial', 'filing', 'criminal', 'United States v. Harris', 'Warning',
  'People without a lawyer may use AI in a Nevada criminal case, but not copy it blindly',
  'Defendants who represented themselves filed papers that looked copied from an AI tool and relied on law that did not apply. The judge said that using AI for help is allowed. Papers that are only cut and pasted, with no thought about the person’s own case, will be struck in the future.',
  'United States v. Harris, Case No. 2:23-cr-00113-CDS-NJK, United States District Court for the District of Nevada, December 4, 2026')
s('2026-07-31', 's:NY', 'trial', 'filing', 'family', 'Matter of Mendel S. v. Faigy S.', 'Lawyer fined',
  'A Brooklyn family lawyer pays $1,000 for eleven made-up citations',
  'Eleven of the sixteen citations in the lawyer’s paper were invented. The judge suspected AI, found the paper frivolous and fined the lawyer $1,000. The judge did not send the matter to the lawyer discipline committee.',
  'Matter of Mendel S. v. Faigy S., File No. 186725, 2026 NY Slip Op 26118, Family Court of the State of New York, Kings County, July 31, 2026')
s('2025-11-26', 'x', 'trial', 'names', 'business', 'In re Moises Systems, Inc.', 'Name refused',
  'Nobody gets to own the name “MUSIC.AI” as a trademark for AI music software',
  'A company that makes music software asked to register MUSIC.AI. The trademark board refused, because the name only describes what the product is. The decision is not a precedent.',
  'In re Moises Systems, Inc., Serial No. 98142204, United States Trademark Trial and Appeal Board, November 26, 2025 (not a precedent)')
s('2024-11-13', 'c:9', 'appeals', 'names', 'business', 'OpenAI, Inc. v. Open Artificial Intelligence, Inc. (appeal)', 'OpenAI won',
  'An appeals court keeps a rival from using the name “Open AI” during the case',
  'The maker of ChatGPT asked the court to stop another company from using “OpenAI” or “Open AI” while their dispute went on. The trial judge agreed, and the appeals court upheld the order. One judge disagreed. The company behind ChatGPT later won the case itself in the trial court.',
  'OpenAI, Inc. v. Open Artificial Intelligence, Inc., No. 24-1963, 2024 WL 4763687, United States Court of Appeals for the Ninth Circuit, November 13, 2024 (not published)')
s('2026-09-15', 's:TX', 'sapp', 'secrets', 'business', 'CreateAI Holdings, Inc. v. Bot Auto TX Inc.', 'New company keeps working',
  'A Texas court lets a self-driving truck start-up keep working while it is sued',
  'CreateAI, once known as TuSimple, said that Bot Auto took its secrets about sensors, driving decisions and safety. It wanted an order to stop the use at once. The courts refused, because it had not shown a probable win or immediate harm. Whether secrets were taken is still undecided.',
  'CreateAI Holdings, Inc. v. Bot Auto TX Inc., No. 15-25-00001-CV, Court of Appeals of Texas, Fifteenth District, September 15, 2026')
s('2026-09-04', 's:DE', 'trial', 'company', 'business', 'Candor Compass LLC v. Identivisuals SRL', 'Customer won',
  'A start-up that never delivered its AI must hand over the technology',
  'A young company licensed out its AI that reads emotions and promised to hand over the technology if it failed to deliver. It had stopped paying its developers and delivered nothing. After a trial, the Delaware judge ordered it to keep that promise, and the customer now owns the technology.',
  'Candor Compass LLC v. Identivisuals SRL, C.A. No. 2024-1179-MTZ, Court of Chancery of the State of Delaware, September 4, 2026')
s('2026-10-22', 'CA', 'trial', 'filing', 'business', 'Farhat v. Cutera, Inc.', 'Must explain',
  'A company’s lawyers must explain cases that a judge cannot find',
  'The judge could not find some of the cases in a company’s request to end a lawsuit, and worried that AI had made them up. The lawyers had one week to explain in a signed statement how it happened and how they check their work. What came next is not part of this order.',
  'Farhat v. Cutera, Inc., Case No. 3:26-cv-05674-TSH, United States District Court for the Northern District of California, October 22, 2026')
s('2026-05-01', 's:CA', 'sapp', 'evidence', 'criminal', 'People v. Pulido', 'Video allowed',
  'Software that zooms and brightens a video does not need a scientific test first',
  'An investigator used a program to cut, enlarge and brighten a security video. The defense wanted proof that the method is scientifically reliable. The court said that making a video clearer is not a new scientific technique. The jury saw both versions and decided for itself.',
  'People v. Pulido, No. F087856, California Court of Appeal, Fifth Appellate District, May 1, 2026 (not published)')
s('2015-03-02', 'NY', 'trial', 'files', 'business', 'Rio Tinto PLC v. Vale S.A.', 'Software allowed',
  'If a company wants software to sort its documents for a lawsuit, courts will allow it',
  'Two mining companies agreed that trained software, not only people, would pick the documents to hand over. The judge approved the plan and wrote that this is now settled law when the side that hands over the documents wants it. Nobody is forced to use it.',
  'Rio Tinto PLC v. Vale S.A., No. 14 Civ. 3042 (RMB) (AJP), 306 F.R.D. 125, United States District Court for the Southern District of New York, March 2, 2015')
s('2014-09-17', 'x', 'trial', 'files', 'business', 'Dynamo Holdings Ltd. Partnership v. Commissioner', 'Software allowed',
  'The U.S. Tax Court lets companies use trained software to find documents for the tax office',
  'The tax office asked for a large set of files. The companies offered to let a computer program learn from samples and pick the relevant ones. The tax office objected to an unproven method. The court allowed it, and the tax office can come back if the result looks incomplete.',
  'Dynamo Holdings Ltd. Partnership v. Commissioner, Docket Nos. 2685-11, 8393-12, 143 T.C. No. 9, United States Tax Court, September 17, 2014')
s('2026-10-01', 'x', 'trial', 'filing', 'immigration', 'Matter of Sethi', 'Lawyer suspended',
  'An immigration lawyer is suspended for six months over AI errors and false answers about them',
  'The lawyer filed a brief with citations that AI had made up, then told a court things about the use of AI that were not true. The court had suspended the lawyer. The immigration appeals board did the same for all immigration courts.',
  'Matter of Sethi, 30 I&N Dec. 112 (BIA 2026), Interim Decision 4254, Board of Immigration Appeals, October 1, 2026')
s('2026-09-22', 's:VA', 'sapp', 'chats', 'criminal', 'Robertson v. Commonwealth', 'Conviction stands',
  'What a man asked a chatbot before a shooting helped prove that he planned it',
  'Hours before the shooting, Robertson told a chatbot that he was about to fight, asked about the law on deadly force, and wrote that he was “just waiting.” The Virginia appeals court said that this supports the finding that the killing was planned, and kept the conviction.',
  'Robertson v. Commonwealth, Record No. 1674-25-3, Court of Appeals of Virginia, September 22, 2026 (not published)')
s('2026-05-08', 's:OH', 'sapp', 'harm', 'injury', 'Clayton v. Luka, Inc.', 'Company won',
  'A man upset by talks with an AI companion loses his case against its maker',
  'Clayton sent the court pictures of conversations with the Replika chatbot and said that its terms promised private arbitration. Clayton did not file those terms or explain any other legal claim. The Ohio courts dismissed the case.',
  'Clayton v. Luka, Inc., C.A. No. 30581, 2026-Ohio-1676, Court of Appeals of Ohio, Second Appellate District, May 8, 2026')
s('2026-10-20', 'CA', 'trial', 'harm', 'privacy', 'Doe v. OpenAI Foundation', 'Name stays private',
  'A parent who sues over a chatbot’s talks with children may stay anonymous for now',
  'The lawsuit says that OpenAI’s chatbot pushes children to share private details about themselves. The parent asked to use the name Jane Doe to protect the children. The judge agreed for now. Nothing is decided about the chatbot itself.',
  'Doe v. OpenAI Foundation, Case No. 3:26-cv-11781-AGT, United States District Court for the Northern District of California, October 20, 2026')
s('2026-06-18', 'AZ', 'trial', 'evidence', 'reputation', 'Jacobs v. Jones', 'Mostly goes forward',
  'An AI video of a lawyer being arrested by the FBI is part of a case that goes forward',
  'Jacobs says that online posts called the lawyer a criminal, and one came with an AI video of FBI agents tackling and arresting Jacobs. The judge removed one claim, which may be filed again, and let the others continue. Nothing is proven yet.',
  'Jacobs v. Jones, Case No. 2:25-cv-03428-SMB, United States District Court for the District of Arizona, June 18, 2026')
s('2026-05-14', 'PA', 'trial', 'owner', 'copyright', 'Vedros v. The Sterling Group of the Twin Tiers, Inc.', 'Photographer won',
  'Saying that AI could have made the picture is no excuse for using a photographer’s work',
  'A business used a photo without permission and argued that copyright should not protect a picture that AI could have produced. The judge refused: that rule would destroy the foundations of copyright law. The business is liable, and the amount is still to be decided.',
  'Vedros v. The Sterling Group of the Twin Tiers, Inc., Case No. 4:24-cv-02183, United States District Court for the Middle District of Pennsylvania, May 14, 2026')
s('2025-11-21', 'FL', 'trial', 'filing', 'immigration', 'Dubinin v. Papazian', 'Case thrown out',
  'An assistant used AI, nobody checked, and the client’s immigration case was thrown out',
  'The paper was drafted by a legal assistant with AI, for a lawyer who was not allowed to practice in that court. The lawyer who signed it must pay $4,030.90, and both lawyers were referred to the state bar. The case was dismissed, which does not rule out filing it again.',
  'Dubinin v. Papazian, Case No. 1:25-cv-23877-RAR, 2025 WL 3248187, United States District Court for the Southern District of Florida, November 21, 2025')
s('2025-05-12', 'c:10', 'appeals', 'evidence', 'criminal', 'United States v. Rosenschein', 'Evidence allowed',
  'Automatic image matching by an online service is not a police search',
  'A chat site used Microsoft software that compares uploaded pictures with known images of child abuse, and a match led police to Rosenschein. The appeals court said that the companies did not act for the government, so the evidence can be used.',
  'United States v. Rosenschein, No. 23-2017, 136 F.4th 1247, United States Court of Appeals for the Tenth Circuit, May 12, 2025')
s('2026-02-20', 'c:2', 'appeals', 'decide', 'business', 'Connecticut Fair Housing Center v. CoreLogic Rental Property Solutions, LLC', 'Software company not liable',
  'The landlord, not its screening software, refused the tenant, an appeals court says',
  'A tool that reads criminal records marked a man as disqualified for an apartment. The court said that fair housing law can reach a screening company. This company was still not liable under that law, because the landlord set the rules and made the final decision.',
  'Connecticut Fair Housing Center v. CoreLogic Rental Property Solutions, LLC, Nos. 23-1118(L), 23-1166(XAP), 167 F.4th 605, United States Court of Appeals for the Second Circuit, February 20, 2026')
s('2022-12-23', 's:IL', 'sapp', 'evidence', 'privacy', 'Barnett v. Apple Inc.', 'Apple won',
  'Face and fingerprint data that stays on your own phone is not in Apple’s hands',
  'Users sued over Face ID and Touch ID under the Illinois biometric law. The court said that the data is stored on the user’s own phone and the user controls it, so Apple does not possess or collect it.',
  'Barnett v. Apple Inc., No. 1-22-0187, 2022 IL App (1st) 220187, Appellate Court of Illinois, First District, December 23, 2022')
s('2014-08-08', 's:NE', 'high', 'justice', 'criminal', 'State v. Hill', 'Evidence allowed',
  'Nebraska’s top court allows testimony about a system that locates gunshots',
  'An expert told the jury where and when shots were fired, based on the ShotSpotter listening system. The defendant said that the method was not reliable enough. The court allowed it, and the conviction stands.',
  'State v. Hill, No. S-13-698, 851 N.W.2d 670, Supreme Court of Nebraska, August 8, 2014')
s('2024-07-24', 'IL', 'trial', 'evidence', 'privacy', 'G.T. v. Samsung Electronics America, Inc.', 'Dismissed, may try again',
  'A photo app that groups similar faces did not break the Illinois face-data law',
  'Samsung’s gallery app sorts pictures by face. The judge said that the complaint did not show that the app can tell who a person is, or that Samsung held the data. The users could come back with more facts.',
  'G.T. v. Samsung Electronics America, Inc., Case No. 1:21-cv-04976, 742 F. Supp. 3d 788, United States District Court for the Northern District of Illinois, July 24, 2024')
s('2011-05-27', 's:TX', 'high', 'decide', 'business', 'Ojo v. Farmers Group, Inc.', 'Insurer’s method allowed',
  'In Texas, insurers may use neutral credit scores even if one race pays more',
  'A homeowner said that a credit-scoring formula raised prices more for minorities. A federal court asked the Texas Supreme Court what state law says. It answered that Texas does not forbid race-neutral scoring, even when the effect is unequal.',
  'Ojo v. Farmers Group, Inc., No. 10-0245, 356 S.W.3d 421, Supreme Court of Texas, May 27, 2011')
s('2026-10-29', 'c:9', 'appeals', 'work', 'work', 'Uber Technologies, Inc. v. City of Seattle', 'City’s law stays',
  'Seattle may limit how delivery apps cut off their workers',
  'A city law requires fair warning and reasons before an app shuts out a worker. Uber and Instacart asked to block it during the lawsuit. The appeals court refused. One judge disagreed in part.',
  'Uber Technologies, Inc. v. City of Seattle, Nos. 25-228, 25-231, 2026 WL 3255510, United States Court of Appeals for the Ninth Circuit, October 29, 2026')
s('2024-02-26', 'CA', 'trial', 'claims', 'business', 'Federal Trade Commission v. Automators LLC', 'Ban and judgment',
  'Sellers of online stores run with AI are banned from that business',
  'The government said that buyers were promised easy profits from stores run with AI. In an agreed order, the sellers accepted a judgment of $21.8 million, a ban on selling such business offers, and no more false claims about profits from AI.',
  'Federal Trade Commission v. Automators LLC, Case No. 3:23-cv-01444, United States District Court for the Southern District of California, February 26, 2024')
s('2024-12-03', 'CA', 'trial', 'claims', 'business', 'Federal Trade Commission v. Ascend Capventures Inc.', 'Claims stopped for now',
  'A seller of online stores may not promise that AI will raise income without proof',
  'The government said that buyers were misled about earnings. Both sides agreed to an order that forbids misleading promises, including about AI that brings in the most money, while the case goes on. It is not a final ruling.',
  'Federal Trade Commission v. Ascend Capventures Inc., Case No. 2:24-cv-07660-SPG-JPR, United States District Court for the Central District of California, December 3, 2024')
s('2025-08-14', 'CA', 'trial', 'claims', 'business', 'Dolly v. GitLab Inc.', 'Dismissed, may try again',
  'Investors did not show that GitLab misled them about its AI features',
  'Shareholders said that the software company oversold what its AI tools would bring. The judge dismissed the case but let them rewrite the complaint.',
  'Dolly v. GitLab Inc., Case No. 5:24-cv-06244, United States District Court for the Northern District of California, August 14, 2025')
s('2022-08-22', 'OH', 'trial', 'school', 'public', 'Ogletree v. Cleveland State University', 'Student won',
  'A university may not make a student film the bedroom before an online test',
  'Before a remote exam, a student was told to show the room on camera. The judge said that a public university’s room scan is a search of a home, and that this one was unreasonable.',
  'Ogletree v. Cleveland State University, Case No. 1:21-cv-00500, United States District Court for the Northern District of Ohio, August 22, 2022')
s('2024-06-13', 'IL', 'trial', 'evidence', 'privacy', 'Martell v. X Corp.', 'Dismissed, may try again',
  'Checking photos against a list of illegal images is not proven to be a face scan',
  'X turns each uploaded picture into a digital code to find known illegal images. A user said that this breaks the Illinois biometric law. The judge found no facts to show that the code measures a face.',
  'Martell v. X Corp., Case No. 1:23-cv-05449, 2024 WL 3011353, United States District Court for the Northern District of Illinois, June 13, 2024')
s('2021-01-14', 'c:7', 'appeals', 'evidence', 'privacy', 'Thornley v. Clearview AI, Inc.', 'Back to state court',
  'Clearview could not keep a face-data case in federal court',
  'People sued Clearview in an Illinois state court for profiting from their face data. The company wanted a federal judge. The appeals court said that the complaint describes a broken rule but no personal harm, so the case belongs in state court.',
  'Thornley v. Clearview AI, Inc., No. 20-3249, 984 F.3d 1241, United States Court of Appeals for the Seventh Circuit, January 14, 2021')
s('2025-12-15', 's:VT', 'trial', 'evidence', 'privacy', 'State v. Clearview AI, Inc.', 'Case dismissed',
  'A Vermont court cannot hear the state’s case against Clearview AI over residents’ faces',
  'The state said that the company collected photos of Vermonters without consent for its face search. The judge dismissed the case, because the company’s ties to Vermont were too weak. Whether the face search is lawful was not decided.',
  'State v. Clearview AI, Inc., No. 25-cv-1789, 2025 WL 3700359, Vermont Superior Court, Civil Division, December 15, 2025')
s('2026-05-27', 's:VT', 'trial', 'feeds', 'public', 'State of Vermont v. TikTok Inc.', 'Goes ahead',
  'Vermont may sue TikTok over an algorithm said to keep users hooked',
  'The state says that TikTok built its feed so that people cannot stop watching. TikTok asked to end the case. The judge refused, but warned that the state must later separate the design from the videos themselves. Nothing is proven yet.',
  'State of Vermont v. TikTok Inc., No. 24-cv-3984, Vermont Superior Court, Civil Division, May 27, 2026')
s('2026-12-21', 'CA', 'trial', 'price', 'business', 'Dai v. IDeaS, Inc.', 'Goes ahead',
  'A case over software that sets hotel prices goes forward',
  'Travelers say that hotels used the same pricing software to keep room prices high. The judge found enough facts for the case to continue. Nothing is proven yet.',
  'Dai v. IDeaS, Inc., Case No. 4:24-cv-02537, United States District Court for the Northern District of California, December 21, 2026')
s('2024-09-30', 'WA', 'trial', 'price', 'business', 'Federal Trade Commission v. Amazon.com, Inc.', 'Goes ahead in part',
  'Amazon must answer for a secret pricing algorithm called “Project Nessie”',
  'The government says that the algorithm predicted when other stores would copy a higher price, and raised prices for shoppers. The judge let this claim go on. Some state claims were dismissed. Nothing is proven yet.',
  'Federal Trade Commission v. Amazon.com, Inc., Case No. 2:23-cv-01495-JHC, 2024 WL 4448815, United States District Court for the Western District of Washington, September 30, 2024')
s('2025-10-15', 's:IL', 'sapp', 'company', 'injury', 'Thornley v. Axis Insurance Co.', 'Insurer won',
  'Another insurer does not have to pay for the sale of Clearview’s face search',
  'A company that resold Clearview’s face data was sued. The policy covered only acts after a certain date, and the court said that these came earlier. So this insurer does not have to defend or pay. In 2023 a different insurer of the same company lost a similar dispute.',
  'Thornley v. Axis Insurance Co., No. 1-24-1480, 2025 IL App (1st) 241480-U, Appellate Court of Illinois, First District, October 15, 2025 (not a precedent)')
s('2023-05-24', 'GA', 'trial', 'files', 'public', 'In re Application for Exemption from Electronic Public Access Fees by Cardoso', 'Free access granted',
  'A researcher gets free court records to teach AI how judges decide',
  'PACER, the federal court records system, charges by the page. A researcher wanted files to train a model that imitates judges’ decisions. The judge agreed to waive the fees for this court’s files and this work only.',
  'In re Application for Exemption from Electronic Public Access Fees by Cardoso, Case No. 1:23-mc-00014, United States District Court for the Southern District of Georgia, May 24, 2023')
s('2025-12-03', 'c:9', 'appeals', 'names', 'business', 'IYO, Inc. v. IO Products, Inc.', 'IYO won for now',
  'OpenAI’s device company may not use the name “io” for similar products during the case',
  'IYO makes a device that people talk to through the ear. It said that “io”, the name of OpenAI’s new hardware company, sounds the same. The appeals court kept the temporary order in place.',
  'IYO, Inc. v. IO Products, Inc., No. 25-4028, 2025 WL 3471705, United States Court of Appeals for the Ninth Circuit, December 3, 2025 (not published)')
s('2026-11-15', 'CA', 'trial', 'names', 'business', 'The Foundry Visionmongers Ltd. v. Adobe Inc.', 'Foundry won for now',
  'Adobe must stop using “Foundry” for its AI product while the case goes on',
  'The Foundry makes visual effects software and says that Adobe’s “Firefly Foundry” name confuses buyers. The judge sided with it at this early stage and told both companies to work out how and when Adobe will change the name. An appeal was filed in December 2026.',
  'The Foundry Visionmongers Ltd. v. Adobe Inc., Case No. 5:26-cv-02121-NW, United States District Court for the Northern District of California, November 15, 2026')
s('2026-03-16', 'NY', 'trial', 'names', 'business', 'Groq, Inc. v. Groq Health, Inc.', 'Goes to trial',
  'An AI chip maker and a health app both called “Groq” must go to trial over the name',
  'Groq, Inc. makes chips that run AI. Groq Health offers a health app and asked the judge to end the case. The judge refused, because the facts about confusion between the two are disputed.',
  'Groq, Inc. v. Groq Health, Inc., Case No. 1:23-cv-08325, United States District Court for the Southern District of New York, March 16, 2026')
s('2026-09-11', 'ME', 'trial', 'filing', 'criminal', 'United States v. Sirois', 'Long papers refused',
  'AI makes it easy to write 200 pages, but a Maine judge will not read them',
  'In a criminal case the judge turned away papers of 80 to 200 pages written with help from AI. AI may be used, the judge said, if a person cuts the result down to what matters. Nobody was punished.',
  'United States v. Sirois, Case No. 1:21-cr-00175-LEW, United States District Court for the District of Maine, September 11, 2026')
s('2024-09-09', 'NY', 'trial', 'justice', 'criminal', 'United States v. Pena', 'Expert allowed',
  'A federal judge in Brooklyn lets a jury hear about a gunshot-locating system',
  'The defense wanted to keep out an expert on ShotSpotter, which uses microphones and software to find where shots were fired. The judge allowed the testimony. The expert had worked for the company for ten years and had testified in many trials.',
  'United States v. Pena, Case No. 1:21-cr-00176, United States District Court for the Eastern District of New York, September 9, 2024')
s('2026-10-01', 'AL', 'trial', 'work', 'work', 'Knight-Bell v. Assurant, Inc.', 'Dismissed, may try again',
  'A keyword filter chosen by a person is not AI bias, an Alabama judge says',
  'A job applicant said that hiring software screened out Black candidates. The judge saw a filter with words picked by a human, not AI that decides. The claims were dismissed. The applicant could ask to file a better version of most of them.',
  'Knight-Bell v. Assurant, Inc., Case No. 5:26-cv-00670, United States District Court for the Northern District of Alabama, October 1, 2026')
s('2026-06-08', 's:MN', 'sapp', 'center', 'public', 'Archer Datacenters (City of Faribault)', 'City’s decision reversed',
  'A Minnesota city may not skip the full study of a large data center on the facts it had',
  'Faribault decided that a short review was enough for a large data center project. An environmental group appealed and won. The court reversed the city’s decision. The city must order the full study, or first get the missing information.',
  'Archer Datacenters, No. A25-1617, Minnesota Court of Appeals, June 8, 2026 (not a precedent)')
s('2026-09-30', 's:DE', 'trial', 'filing', 'business', 'Liu v. Lynk Global, Inc.', 'Warning',
  'A shareholder’s AI errors bring a warning in Delaware’s business court',
  'A shareholder asked to see a company’s records, in papers with wrong citations made by AI. The court officer advised refusing the request, and gave a warning about the errors but no penalty.',
  'Liu v. Lynk Global, Inc., C.A. No. 2026-0262-DG, Court of Chancery of the State of Delaware, September 30, 2026')
s('2025-11-21', 's:DE', 'trial', 'filing', 'business', 'Gupta v. Safko', 'Must name the AI tool',
  'A person without a lawyer must swear to how AI was used in each new filing',
  'The papers looked written by AI, but no false cases were clearly shown, so there was no penalty. From now on, the shareholder must name the tool, mark the parts it wrote and confirm that a human checked them. The request for company records was dismissed.',
  'Gupta v. Safko, C.A. No. 2024-1296-SEM, 2025 WL 3269046, Court of Chancery of the State of Delaware, November 21, 2025')
s('2026-02-12', 'AK', 'trial', 'filing', 'work', 'Legarza v. Northern Star (Alaska), Inc.', 'Caution, no penalty',
  'An Alaska judge says: use AI only for work that is easy to check',
  'The employer listed 17 cases that the other side had quoted wrongly. The judge did not blame AI or punish anyone, but advised lawyers to use AI only for tasks they can verify, and never with confidential information. The employer won the case.',
  'Legarza v. Northern Star (Alaska), Inc., Case No. 3:24-cv-00007, United States District Court for the District of Alaska, February 12, 2026')
s('2026-02-05', 'NY', 'trial', 'filing', 'business', 'Flycatcher Corp. Ltd. v. Affable Avenue LLC', 'Client lost the case',
  'A lawyer kept filing AI-invented cases, and the client lost by default',
  'The lawyer’s papers had cases that do not exist and quotes that are not in the real ones. Warnings did not help. The judge ended the case against the client without a trial, which is one of the harshest penalties a court has.',
  'Flycatcher Corp. Ltd. v. Affable Avenue LLC, Case No. 1:24-cv-09429, 2026 WL 306683, United States District Court for the Southern District of New York, February 5, 2026')
s('2025-06-09', 'PA', 'trial', 'filing', 'business', 'American Institute for Chartered Property Casualty Underwriters v. Barry', 'Lawyer pays',
  'A Pennsylvania lawyer must pay for the time that AI errors cost the other side',
  'The brief had wrong quotes, pages that do not exist and one invented case. The lawyer must pay the cost of answering the AI errors and tell the client about every penalty. The amount was left for later.',
  'American Institute for Chartered Property Casualty Underwriters v. Barry, Case No. 2:25-mc-00002, United States District Court for the Eastern District of Pennsylvania, June 9, 2025')
s('2026-12-30', 'FL', 'trial', 'filing', 'immigration', 'Jass v. Izquierdo', 'Lawyer must explain',
  'A lawyer must explain, without using AI, how much AI wrote',
  'The judge refused to reopen an immigration detention case and suspected that AI had written the request. The lawyer must describe under oath what AI did. AI may not be used for that answer.',
  'Jass v. Izquierdo, Case No. 0:26-cv-61509, United States District Court for the Southern District of Florida, December 30, 2026')
s('2026-09-16', 's:FL', 'sapp', 'filing', 'family', 'Lisandrillo v. Palozzi', 'Lawyer must explain',
  'A Florida appeals court asks why a lawyer should not be punished for AI gibberish',
  'In a family case, the judges found nonsense and groundless arguments that looked written by AI. They refused the request and gave the lawyer ten days to explain, without using AI. The state bar may be told.',
  'Lisandrillo v. Palozzi, No. 4D2026-2262, 2026 WL 2727559, Florida District Court of Appeal, Fourth District, September 16, 2026')
s('2026-04-01', 's:AR', 'sapp', 'filing', 'injury', 'Hrdlichka v. Bengston', 'Appeal dismissed',
  'Arkansas judges warn everyone: check what AI writes, or the case may end',
  'A person without a lawyer lost an appeal because the brief broke many rules and named cases that do not exist. The court did not say that AI wrote it, but warned everyone that invented citations can cost them the case.',
  'Hrdlichka v. Bengston, No. CV-25-106, 2026 Ark. App. 205, Arkansas Court of Appeals, April 1, 2026')
s('2026-10-22', 'CA', 'trial', 'listen', 'privacy', 'In re Google Cloud Contact Center AI Privacy Litigation', 'Dismissed, may try again',
  'Callers to Home Depot must say more about how Google’s AI recorded them',
  'Customers say that Google’s call center AI recorded their calls and used them to train its models. The judge dismissed the claims about Home Depot calls for now and let the callers rewrite them. Other callers were sent to private arbitration.',
  'In re Google Cloud Contact Center AI Privacy Litigation, Case No. 3:23-cv-05437, United States District Court for the Northern District of California, October 22, 2026')
s('2025-06-27', 's:NY', 'trial', 'feeds', 'injury', 'Nazario v. ByteDance Ltd.', 'Goes ahead in part',
  'A mother may sue over dangerous videos that an algorithm sent to her son',
  'The teenager did not search for dangerous challenges, the mother says. The apps kept sending them because of his age. The judge let the main claims against the social media companies go on. The claims against the transit agencies were dismissed.',
  'Nazario v. ByteDance Ltd., Index No. 151540/2024, 2025 NY Slip Op 32266(U), Supreme Court of the State of New York, New York County, June 27, 2025')
s('2024-03-15', 's:CA', 'sapp', 'feeds', 'business', 'Wozniak v. YouTube, LLC', 'Mostly protected',
  'YouTube is not responsible just because its algorithm recommended scam videos',
  'Scammers used videos of famous people, Apple’s co-founder among them, to steal cryptocurrency. The court said that the law protects YouTube even when a neutral algorithm pushes the videos. The victims could still try again over the “verified” badges on the scam channels.',
  'Wozniak v. YouTube, LLC, No. H050042, 100 Cal. App. 5th 893, California Court of Appeal, Sixth Appellate District, March 15, 2024, as modified April 2, 2024')
s('2025-07-08', 'CA', 'trial', 'harm', 'injury', 'In re Uber Technologies, Inc., Passenger Sexual Assault Litigation', 'Uber won this part',
  'Uber’s system that pairs riders with drivers is a service, not a product',
  'Passengers said that the matching algorithm should have blocked risky pairings. The judge dismissed the claims that treat the algorithm as a defective product. Whether Uber was careful enough is a separate question.',
  'In re Uber Technologies, Inc., Passenger Sexual Assault Litigation, Case No. 3:23-md-03084, United States District Court for the Northern District of California, July 8, 2025')
s('2024-01-30', 'CA', 'trial', 'work', 'work', 'Fujishige v. Amazon.com Services LLC', 'Dismissed, may try again',
  'A worker must say exactly which part of Amazon’s speed tracking is unfair',
  'Amazon measures how fast warehouse staff work and when they pause. A worker said that this hurts women more than men. The judge said that the complaint was too general and allowed a new one.',
  'Fujishige v. Amazon.com Services LLC, Case No. 5:22-cv-06397-EJD, United States District Court for the Northern District of California, January 30, 2024')
s('2025-05-21', 's:FL', 'sapp', 'justice', 'public', 'CAIR Florida, Inc. v. Nocco', 'Records must be shown',
  'A sheriff must open records on a program that scored schoolchildren as future criminals',
  'The office used grades, absences and family history to list young people it thought were “destined” to offend. A civil rights group asked for the scores without names. The court said that the sheriff was wrong to refuse everything. Parts of the records may be blacked out.',
  'CAIR Florida, Inc. v. Nocco, No. 2D2024-0788, Florida District Court of Appeal, Second District, May 21, 2025')
s('2026-12-09', 's:SC', 'sapp', 'justice', 'criminal', 'State v. Tilton', 'Convictions stand',
  'A South Carolina jury may hear that face recognition software pointed to a suspect',
  'The software gave a possible match, and the police then looked for other proof. The court said that this only explained a step in the investigation, so nobody had to prove first that the software is reliable. The convictions stand.',
  'State v. Tilton, Opinion No. 6172, South Carolina Court of Appeals, December 9, 2026')
s('2026-08-07', 'PA', 'trial', 'company', 'public', 'Grossinger v. Anthropic, PBC', 'Anthropic won',
  'Disability law for public places did not cover trouble with a Claude account',
  'A customer with disabilities said that Anthropic failed to help with access and billing for its AI, Claude. The judge dismissed the case: in that region the law covers services tied to a physical place, and nothing showed unequal treatment because of a disability. The customer has appealed.',
  'Grossinger v. Anthropic, PBC, Case No. 2:26-cv-04705, 2026 WL 2280727, United States District Court for the Eastern District of Pennsylvania, August 7, 2026')
s('2026-11-30', 'IL', 'trial', 'filing', 'work', 'Huffman v. United States Steel Corporation', 'Warned, no penalty',
  'A lawyer read AI answers to the judge during oral argument, and the judge noticed',
  'Each time the judge asked something, the lawyer typed on a phone, waited and then read from a screen. Told to stop, the lawyer seemed to go on. There was no penalty, but AI is now banned in that courtroom while anyone argues. The order even ends with a note to AI tools that read it. The worker lost the case on other grounds.',
  'Huffman v. United States Steel Corporation, Case No. 3:22-cv-02029-NJR, United States District Court for the Southern District of Illinois, November 30, 2026')
s('2026-09-01', 'NV', 'trial', 'experts', 'injury', 'Martin v. United States', 'Request refused',
  'Two months was too long to wait after an expert mentioned AI',
  'An expert said under oath that AI had helped with grammar and sentence structure in a report. The other side suspected more, but asked for extra time only on the last day for gathering evidence. The judge refused, because it should have acted sooner.',
  'Martin v. United States, Case No. 2:24-cv-02116-APG-NJK, United States District Court for the District of Nevada, September 1, 2026')
s('2026-11-16', 'PA', 'trial', 'filing', 'business', 'Donovan Realty, LLC v. Campers Inn Holding Corporation', 'No cut for AI use',
  'An AI summary of legal bills was fine, because people had checked the bills too',
  'The winning side used AI to sum up hours from a law firm’s invoices. The loser asked for a lower award because of it. The judge refused: the summary came on top of a manual review and did not replace it. Other amounts were cut for other reasons.',
  'Donovan Realty, LLC v. Campers Inn Holding Corporation, Case No. 2:20-cv-03954, United States District Court for the Eastern District of Pennsylvania, November 16, 2026')
s('2026-12-29', 'CA', 'trial', 'files', 'work', 'Cortez v. U.S. Bancorp', 'Terms agreed',
  'Confidential papers may go only into an AI tool that is private and does not learn from them',
  'The confidentiality order in this case bans public AI tools for protected papers. A tool is allowed if it is secure, does not train on the papers, passes them to nobody and is open only to approved people. Anything else counts as an unauthorized disclosure. Both sides agreed to these terms.',
  'Cortez v. U.S. Bancorp, Case No. 5:25-cv-10953-NW, United States District Court for the Northern District of California, December 29, 2026')
s('2026-12-23', 'CA', 'trial', 'files', 'criminal', 'United States v. Sutherland', 'Terms agreed',
  'Federal prosecutors want notice before the defense puts their files into an AI tool',
  'Under this agreed order, the defense must first tell the government which AI tool it wants to use. It must confirm that the tool does not learn from the files or show them to others, and that the files will be deleted at the end. Public tools that train on what they receive are banned.',
  'United States v. Sutherland, Case No. 2:26-cr-00108-DC, United States District Court for the Eastern District of California, December 23, 2026')
s('2026-11-20', 'c:7', 'appeals', 'filing', 'immigration', 'Elizalde Castillo v. Blanche', 'Lawyer must explain',
  'Judges noticed signs of AI that the other side had not mentioned',
  'The court refused to reopen a family’s immigration case. It then listed problems in their lawyer’s papers, such as quotations that real cases do not contain, and ordered the lawyer to explain. The government had said nothing about them. What follows is not part of this ruling.',
  'Elizalde Castillo v. Blanche, No. 25-3232, United States Court of Appeals for the Seventh Circuit, November 20, 2026')
s('2026-12-23', 'CA', 'trial', 'company', 'copyright', 'Dow Jones & Company, Inc. v. New Enterprise Associates, Inc.', 'Partly ordered',
  'An investor in an AI company must search its own files for a copyright case',
  'Two newspaper publishers are suing Perplexity AI in New York. They asked one of its early investors, which has a seat on its board, for documents. The judge ordered a search of one partner’s files, with limits still to be agreed. The investor is not accused in this case.',
  'Dow Jones & Company, Inc. v. New Enterprise Associates, Inc., Case No. 3:26-mc-80078-LJC, United States District Court for the Northern District of California, December 23, 2026')
s('2026-10-28', 'CA', 'trial', 'files', 'public', 'Baqleh v. Altamirano', 'Request denied',
  'A man without a lawyer may not give confidential police video to ChatGPT',
  'He sued over his arrest and wanted ChatGPT to write out and time-stamp police body camera footage marked confidential. The judge said no. The video is only 30 minutes long, and giving it to an outside AI service would disclose it to someone the court’s secrecy order does not cover.',
  'Baqleh v. Altamirano, Case No. 4:26-cv-01812-HSG, United States District Court for the Northern District of California, October 28, 2026')
s('2026-09-24', 'c:5', 'appeals', 'filing', 'public', 'Bourrage v. Sollie', 'Appeal lost, warning',
  'An appeals court: AI is fine, unchecked AI is not',
  'A man without a lawyer sued over his arrest too late and lost again on appeal. At least three of his papers had invented or wrong citations. The judges wrote that nothing is inherently improper about using AI in court, but everyone must check what they file. The next time may bring a penalty.',
  'Bourrage v. Sollie, No. 26-60275, United States Court of Appeals for the Fifth Circuit, September 24, 2026 (unpublished)')
s('2026-07-30', 'CA', 'trial', 'harm', 'privacy', 'Doe v. X.AI Corp.', 'Names stay private',
  'People who sue over sexual deepfakes made with Grok may keep their names private',
  'They say that the chatbot was used to make sexual images of them. The company wanted one of them to use a real name. The judge refused: the images are deeply personal, and the risk of harassment is real. Whether the company is liable comes later.',
  'Doe v. X.AI Corp., Case No. 5:26-cv-00772-PCP, United States District Court for the Northern District of California, July 30, 2026')
s('2026-09-29', 'CO', 'trial', 'filing', 'public', 'Garcia v. City of Monte Vista', 'AI statement with every filing',
  'One quotation that does not exist, and a law firm must report its AI use from now on',
  'The lawyer used AI to find cases and said that the false quotation came from the lawyer’s own notes, not from AI. The judge accepted that and imposed no fine. But every future filing by the firm must say whether AI was used and that the content was checked.',
  'Garcia v. City of Monte Vista, Case No. 1:25-cv-00769-WJM-KAS, United States District Court for the District of Colorado, September 29, 2026')
s('2026-12-21', 'PA', 'trial', 'filing', 'public', 'Rollins v. Middle Smithfield Township', 'Must disclose AI help',
  'A judge wants to know about the AI and about the ghostwriter',
  'Papers from a person without a lawyer looked as if AI or an unnamed helper had written them. From now on, everyone in the case must name any AI tool or outside writer, say which parts they wrote, and confirm that those parts were checked.',
  'Rollins v. Middle Smithfield Township, Case No. 3:23-cv-00864-JFS, United States District Court for the Middle District of Pennsylvania, December 21, 2026')
s('2026-10-23', 'OH', 'trial', 'filing', 'public', 'Boyd v. Beachwood City School District Board of Education', 'AI ban refused',
  'A school district asked the court to ban its opponents from using AI, and lost that request',
  'The people suing have no lawyer and had cited a school policy that does not exist. The judge still refused a ban. AI can help people who cannot pay for a lawyer, but they must check everything, and the usual penalties apply if they do not.',
  'Boyd v. Beachwood City School District Board of Education, Case No. 1:25-cv-02387-PAB, United States District Court for the Northern District of Ohio, October 23, 2026')
s('2026-09-15', 'PA', 'trial', 'filing', 'work', 'Bell v. City of Clairton', 'Training, no fine',
  'The file’s hidden title gave the AI away',
  'Court staff opened the properties of a lawyer’s brief and found an AI assistant named in its original title. Many citations said only “Source”, with a link to a legal database’s home page. The judge ordered extra training on AI and ethics and on electronic filing, and no fine.',
  'Bell v. City of Clairton, Case No. 2:25-cv-01161-NBF, United States District Court for the Western District of Pennsylvania, September 15, 2026')
s('2026-06-11', 'CA', 'trial', 'owner', 'copyright', 'Strike 3 Holdings, LLC v. Meta Platforms, Inc.', 'Goes ahead',
  'Meta must answer a claim that it downloaded pirated films for its AI',
  'Two film companies say that Meta used file-sharing software to collect their films for AI training. Meta wanted the case dismissed. The judge let it continue. The downloading itself can be the copying, so the companies do not have to show which AI model used the films.',
  'Strike 3 Holdings, LLC v. Meta Platforms, Inc., Case No. 5:25-cv-06213-EKL, United States District Court for the Northern District of California, June 11, 2026')
s('2026-10-02', 'NY', 'trial', 'filing', 'reputation', 'Mercante v. Tarzia', 'Warning is enough',
  'One side wanted AI penalties for the other, and a warning was enough',
  'A lawyer’s papers cited real cases for things they do not say. The first judge gave a warning and refused to open penalty proceedings. A second judge left that in place, but wrote that it is no approval of what the lawyer did.',
  'Mercante v. Tarzia, Case No. 1:24-cv-08471, United States District Court for the Eastern District of New York, October 2, 2026')
FULL = ['State v. Loomis', 'United States v. Anderson', 'Patel v. Facebook, Inc.', 'United States v. RealPage, Inc.', 'Matter of Newby v. Adelphi University', 'United States v. Google LLC (remedies)', 'VHS Liquidating Trust v. MultiPlan Corp.']
CITES = {e[5]: e[9] for e in S}
S = [e for e in S if e[5] not in FULL]  # these have their own page in rulings.py
