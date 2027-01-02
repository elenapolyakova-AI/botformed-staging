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
  'State v. Loomis, No. 2015AP157-CR, 881 N.W.2d 749, Supreme Court of Wisconsin, July 13, 2016')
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
  'A man accused of an assault on a bus wanted details of the federal software that had matched his face. The judge said that the victim had picked him out separately and that the match was only a tool of the investigation. The case was not dismissed.',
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
  'SafeRent’s algorithm gives rental applicants a number. The company said that the landlord decides. The judge said that housing law can still reach it, because the score helps decide who gets a home.',
  'Louis v. SafeRent Solutions, LLC, Case No. 1:22-cv-10800, 685 F. Supp. 3d 19, United States District Court for the District of Massachusetts, July 26, 2023')
s('2019-03-25', 'CT', 'trial', 'decide', 'business', 'Connecticut Fair Housing Center v. CoreLogic Rental Property Solutions, LLC', 'Goes ahead',
  'Software that reads criminal records for landlords had to face a lawsuit',
  'A screening tool marked a man with no conviction as disqualified, and he was refused a home. The judge let the case against the software company continue.',
  'Connecticut Fair Housing Center v. CoreLogic Rental Property Solutions, LLC, Case No. 3:18-cv-00705 (VLB), 369 F. Supp. 3d 362, United States District Court for the District of Connecticut, March 25, 2019')
s('2024-07-05', 'CA', 'trial', 'listen', 'privacy', 'Jones v. Peloton Interactive, Inc.', 'Goes ahead',
  'A chat tool that learns from your customers may be listening in',
  'A visitor said that the chat window on Peloton’s website passed messages to another company, which used them to improve its own AI. The judge let the privacy claims go forward. Nobody has been found at fault.',
  'Jones v. Peloton Interactive, Inc., Case No. 3:23-cv-01082, United States District Court for the Southern District of California, July 5, 2024')
s('2024-07-02', 'WA', 'trial', 'listen', 'privacy', 'Gladstone v. Amazon Web Services, Inc.', 'Goes ahead',
  'The cloud provider, not only the bank, had to answer for recorded calls',
  'A bank customer’s calls ran through an Amazon service that records and analyzes them with machine learning. The judge refused to dismiss the case against Amazon. What Amazon intended is a question for later.',
  'Gladstone v. Amazon Web Services, Inc., Case No. 2:23-cv-00491-TL, 739 F. Supp. 3d 846, United States District Court for the Western District of Washington, July 2, 2024')
s('2026-01-13', 'IL', 'trial', 'listen', 'privacy', 'Lisota v. Heartland Dental, LLC', 'Dismissed, may try again',
  'AI on a dental office’s phone line was ordinary business, a judge said',
  'A patient sued because RingCentral’s AI listened to and analyzed her calls. The judge said that processing calls is what a phone company does in the ordinary course of business, so federal wiretap law did not apply.',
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
  'A school expelled a student after it found AI use and sources that do not exist. The judge did not order the school to take the student back. One claim, that the school punished a disability complaint, can go to trial.',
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
  'A business student got an F and a one-year suspension for using AI on an exam. He wanted to graduate with his class. The judge refused, because the harm could be repaired later. Whether he used AI was not decided.',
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
  'Perplexity could launch its Comet browser, but not sell to AI developers with it',
  'A company named Comet makes tools for AI developers. The judge let Perplexity launch a browser with the same name, as long as it says who makes it and stays away from Comet’s customers until trial.',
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
  'Juries.AI makes AI practice trials. It said that a former co-founder kept its confidential information. The judge ordered him not to use it and to return it while the case begins.',
  'Juries.AI, Inc. v. Sheu, Case No. 5:25-cv-10188, 2025 WL 3290235, United States District Court for the Northern District of California, November 25, 2025')
s('2024-05-09', 'CA', 'trial', 'agents', 'business', 'X Corp. v. Bright Data Ltd.', 'Dismissed',
  'X could not use its own terms to stop the copying of public posts',
  'Bright Data collects public posts by machine and sells them. The judge said that X may not build a private copyright system over what its users wrote. The case is not about AI itself, but it matters to anyone who collects web data for AI.',
  'X Corp. v. Bright Data Ltd., Case No. 3:23-cv-03698-WHA, 733 F. Supp. 3d 832, United States District Court for the Northern District of California, May 9, 2024')
s('2026-10-22', 'CA', 'trial', 'company', 'business', 'Rose v. SpaceXAI LLC', 'May stay in court',
  'Grok’s terms were too easy to miss, so a customer may sue in court',
  'A customer complained that a paid Grok subscription renewed by itself. The company wanted private arbitration, as its terms say. The judge said that the notice on the sign-up page was not clear enough.',
  'Rose v. SpaceXAI LLC, Case No. 5:26-cv-05648, United States District Court for the Northern District of California, October 22, 2026')
s('2026-06-16', 'NY', 'trial', 'files', 'injury', 'Velez v. OnePlus Technology (Shenzhen) Co., Ltd.', 'Agreed order',
  'No confidential papers in public AI tools, closed ones are fine',
  'Both sides agreed, and the judge ordered, that confidential papers may not go into public AI tools, not even as a summary. Closed systems are allowed if they do not train on the papers.',
  'Velez v. OnePlus Technology (Shenzhen) Co., Ltd., Case No. 1:25-cv-02432 (RA) (HJR), United States District Court for the Southern District of New York, June 16, 2026')
s('2026-08-18', 'WA', 'trial', 'experts', 'injury', 'LeDoux v. Outliers, Inc.', 'Expert removed, case lost',
  'Invented sources in an expert’s report cost a woman her case',
  'She said that a supplement had harmed her. Her lawyer used AI to make a list of sources for the experts, and nobody caught the invented ones. The judge removed both experts, and without them she lost.',
  'LeDoux v. Outliers, Inc., Case No. 3:24-cv-05808, United States District Court for the Western District of Washington, August 18, 2026')
s('2026-08-12', 'AZ', 'trial', 'experts', 'injury', 'In re Bard Implanted Port Catheter Products Liability Litigation', 'Expert mostly stays',
  'Suspecting that an expert used AI is not enough',
  'A medical device maker said that a patient-side expert had hidden AI use. The point came too late, and the judge added that “mere suspicion” does not remove a witness. Some opinions were excluded for other reasons.',
  'In re Bard Implanted Port Catheter Products Liability Litigation, Case No. 2:23-md-03081, United States District Court for the District of Arizona, August 12, 2026')
s('2015-06-05', 'c:9', 'appeals', 'decide', 'public', 'K.W. v. Armstrong', 'People protected',
  'Idaho had to explain itself before a formula cut disability care',
  'A statistical model set yearly budgets for people with disabilities in Idaho, and many were cut. The court kept an order in place: no cuts without clear notice and a fair hearing. The opinion does not call the model AI.',
  'K.W. ex rel. D.W. v. Armstrong, No. 14-35296, 789 F.3d 962, United States Court of Appeals for the Ninth Circuit, June 5, 2015')
s('2017-11-09', 's:AR', 'high', 'decide', 'public', 'Arkansas Department of Human Services v. Ledgerwood', 'Stopped for now',
  'Arkansas had to stop letting an algorithm set hours of home care',
  'Nurses used to decide how many hours of help a disabled person got. A computer system took over, and nurses could not change its answer. The state’s highest court left a temporary stop in place. The rule itself was not decided then.',
  'Arkansas Department of Human Services v. Ledgerwood, No. CV-17-183, 530 S.W.3d 336, Supreme Court of Arkansas, November 9, 2017')
s('2022-12-09', 'c:8', 'appeals', 'decide', 'public', 'Elder v. Gillespie', 'Goes ahead',
  'Officials could be sued over care cut after an algorithm’s score',
  'Arkansas later used another tool that sorts patients by algorithm. Three people lost care and said that they were not properly told. The court let their case against state officials continue. It was about fair notice, not about AI as such.',
  'Elder v. Gillespie, No. 21-1826, 54 F.4th 1055, United States Court of Appeals for the Eighth Circuit, December 9, 2022')
s('2025-10-22', 'MA', 'trial', 'work', 'work', 'Saint Cyr v. JPMorgan Chase Bank, N.A.', 'Dismissed in part',
  'An AI video interview was not shown to be a lie detector',
  'Massachusetts bans lie detectors in hiring. An applicant said that an AI interview tool was one. The judge said that he had not shown that the bank used it to test honesty. Part of the case went back to state court.',
  'Saint Cyr v. JPMorgan Chase Bank, N.A., Case No. 1:25-cv-11751, 2025 WL 2977935, United States District Court for the District of Massachusetts, October 22, 2025')
s('2026-07-17', 'CA', 'trial', 'work', 'work', 'Doe 1 v. Meta Platforms, Inc.', 'No emergency stop',
  'Workers who say AI picked them for layoffs did not get an emergency stop',
  'Employees said that Meta’s AI counted sick leave against them. Meta denies that AI chose them. The judge refused an emergency order but asked Meta for explanations and set another hearing.',
  'Doe 1 v. Meta Platforms, Inc., Case No. 3:26-cv-07122, United States District Court for the Northern District of California, July 17, 2026')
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
  'AI wrote the papers, nobody checked them, and the law in them was false. The judge ordered $2,750 and six hours of lessons on AI, in person, and removed the papers from the case.',
  'In re Wise, Case No. 25-51132, United States Bankruptcy Court for the Western District of Louisiana, April 9, 2026')
s('2024-08-22', 'NY', 'trial', 'filing', 'public', 'K.K. v. New York City Department of Education', 'ChatGPT ignored',
  'ChatGPT is no evidence of what a lawyer should cost',
  'A law firm asked ChatGPT what its hourly rates should be and gave the judge 14 pages of answers. They held “no probative information,” the judge wrote, and recommended a lower payment.',
  'K.K. v. New York City Department of Education, Case No. 1:23-cv-04430, 2024 WL 4203783, United States District Court for the Southern District of New York, August 22, 2024 (magistrate judge’s recommendation)')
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
  'Three residents challenged the city’s permit and its secrecy agreements with the builder. The appeals court noted public meetings and a complete answer to a records request, and left the permit in place.',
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
  'News publishers had blamed OpenAI and Microsoft for copying by ChatGPT’s users. After a Supreme Court ruling in another case they withdrew the claim that the companies helped those users, and it is closed for good. Their own copying claims go on.',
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
  'Britannica wanted more data on what the AI pulls from the web and what users do. The judge allowed one more copy of the content and six months of user records, with $6,000 a month from Britannica toward the cost.',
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
  'Cameras that read license plates helped officers find a car. The judge said that nine places in one day reveal little about a person’s life. A wider network that follows people everywhere may be judged differently.',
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
  'A publisher asked for the papers that describe the AI models used to choose which large partnerships to audit. The judge agreed that they can be withheld, but told the IRS to show why not one part can be released.',
  'Tax Analysts v. Internal Revenue Service, Case No. 1:25-cv-01409, United States District Court for the District of Columbia, October 14, 2026')
s('2026-09-22', 'x', 'trial', 'decide', 'public', 'Trax International Corp. v. United States', 'Army won',
  'AI helped to review bids for an Army contract, and the contract stands',
  'The losing bidder said that reviewers had leaned on AI. The judge put the AI reviews on the record but found no mistake that came from AI. “More is needed,” the judge wrote, to undo an award.',
  'Trax International Corp. v. United States, Case No. 1:26-cv-00796, United States Court of Federal Claims, September 22, 2026')
s('2026-10-28', 'x', 'trial', 'claims', 'public', 'QTC Medical Services, Inc. v. United States', 'Government won',
  'Is “predictive analytics” AI? For one government contract, close enough',
  'Optum got extra credit for AI in its bid to run military health services. A rival said that the tool was not really AI. The request had not defined the word, the judge said, so the agency’s view was reasonable.',
  'QTC Medical Services, Inc. v. United States, Case No. 1:26-cv-00683, United States Court of Federal Claims, October 28, 2026')
s('2026-06-25', 'DE', 'trial', 'owner', 'copyright', 'Deloitte Consulting LLP v. Sagitec Solutions LLC', 'Left to the jury',
  'Code written by a program can still belong to the person behind it',
  'Deloitte says that a rival copied its software. The rival answered that a computer had produced the files. The judge, borrowing from rulings on AI, said that what counts is how much a human added, and left that to the jury.',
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
  'The trademark board agreed that chat plus GPT describes a chatbot. OpenAI can still register the name, because people have come to know it as one company’s product. Whether “GPT” is free for all was not decided.',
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
  'The lawyer who filed the papers with invented law pays $80,498.72. The local lawyer who lent a name to the case and did little pays $14,205.66. Their clients’ claims had already been dismissed for good.',
  'Couvrette v. Wisnovsky, Case No. 1:21-cv-00157, 2026 WL 800566, United States District Court for the District of Oregon, March 23, 2026')
s('2026-09-23', 's:OR', 'sapp', 'filing', 'family', 'R. M. v. Mohr', '$250 penalty',
  'Oregon charges less when a person without a lawyer admits the mistake',
  'A man appealed a restraining order with three cases that AI had invented. The usual price there is $500 for each. He apologized, and the court asked for $250 in all. The restraining order stays.',
  'R. M. v. Mohr, No. A188092, 353 Or. App. 182, Oregon Court of Appeals, September 23, 2026')
s('2026-05-18', 's:MA', 'trial', 'filing', 'public', 'Wilder v. President and Fellows of Harvard College', 'Lawyer not admitted',
  'Invented cases in Wyoming cost a lawyer a place in a Massachusetts trial',
  'The lawyer’s own firm had built the AI tool that made up the cases, and a Wyoming court had fined the lawyer $1,000. When the same lawyer asked to join a case against Harvard, the Massachusetts judge said no.',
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
  'In a case over a tool that came apart, an expert checked his finished opinion with ChatGPT. The other side wanted him out. The judge let him stay, because the opinion came from his own long experience.',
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
  'A son did not repay his late father’s estate after a $13 million loan went bad. His side’s papers cited things that did not exist. The client and the lawyers must together pay what that cost the other side.',
  'Ader v. Ader, Index No. 653917/2024, 2025 NY Slip Op 51563(U), Supreme Court of the State of New York, New York County, October 1, 2025')
s('2026-01-27', 'VA', 'trial', 'justice', 'privacy', 'Schmidt v. City of Norfolk', 'City won',
  'Cameras that read every license plate did not break the Constitution in Norfolk',
  'Two drivers sued over the city’s Flock cameras, which photograph passing cars and use AI to read their plates. The judge said that the system, as it stands today, is not an illegal search.',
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
  'Arkansas reduced an elderly woman’s hours of care after a computer assessment. The judge ordered the old hours back until the state does a new assessment and sends a notice that explains the cut, including the part the algorithm played.',
  'Jacobs v. Gillespie, Case No. 3:16-cv-00119, United States District Court for the Eastern District of Arkansas, November 1, 2016')
s('2026-08-18', 'MA', 'trial', 'owner', 'copyright', 'UMG Recordings, Inc. v. Suno Inc.', 'New claim allowed',
  'Record companies may argue that Suno broke YouTube’s lock to get its training music',
  'They say that the AI music maker got around a YouTube protection to download songs. The judge let them add that claim, without deciding if it is true. On the same day the judge refused to let them add 61,026 more songs to this case.',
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
  'The money covers 482,460 books taken from pirate libraries, about $3,000 a book before costs. The authors’ lawyers asked for $187.5 million and got about $101.6 million. The deal does not cover what Claude writes, or anything Anthropic does after August 2025.',
  'Bartz v. Anthropic PBC, Case No. 3:24-cv-05417, Docket No. 680, United States District Court for the Northern District of California, July 20, 2026')
s('2026-03-30', 'CA', 'trial', 'agents', 'business', 'Reddit, Inc. v. Anthropic PBC', 'Back to state court',
  'Reddit’s case against Anthropic is about broken promises, not copyright',
  'Reddit says that Anthropic’s robots copied its pages to train Claude, against its terms of use. Anthropic wanted a federal court and copyright law. The judge sent the case back to a California state court. Nobody has decided yet who is right.',
  'Reddit, Inc. v. Anthropic PBC, Case No. 3:25-cv-05643, Docket No. 60, United States District Court for the Northern District of California, March 30, 2026')
FULL = ['State v. Loomis', 'United States v. Anderson', 'Patel v. Facebook, Inc.', 'United States v. RealPage, Inc.', 'Matter of Newby v. Adelphi University', 'United States v. Google LLC (remedies)', 'VHS Liquidating Trust v. MultiPlan Corp.']
CITES = {e[5]: e[9] for e in S}
S = [e for e in S if e[5] not in FULL]  # these have their own page in rulings.py
