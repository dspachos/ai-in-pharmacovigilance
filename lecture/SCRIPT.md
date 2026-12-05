# Preparation script for the lecture

Read this before the lecture. During the lecture, read only the notes panel of the deck, which holds 30 words per slide at most.

The deck: `lecture/index.html`. The source of every number: `lecture/SOURCES.md`. The slides were shortened and the notes were split on 2026-12-05. The talk track below is the full text of the earlier notes, unchanged.

## Questions to expect

- "Which model did you use?" The run used a model behind a LiteLLM endpoint, set by environment variables. The output file does not name it. The point of the lecture is the schema, not the model.
- "Would a better model fix this?" It would lower the rate of slips. It would not add the missing fields: time, interactions and MedDRA are schema changes, not model changes. The agent is a demonstration prototype, and each of the five improvements is a small change.
- "Is patient forum data usable in pharmacovigilance?" As a signal source, with a reviewer, and with the privacy limits on slide 30.
- "How many reactions are never reported?" Hazell and Shakir (Drug Safety 2006, doi:10.2165/00002018-200629050-00003) found a median under-reporting of 94 percent across 37 studies. It is a systematic review, not one primary study. The number is on no slide.
- "How was the 0.87 computed?" Backup slide 36: a two-by-two table of reports, the formula, and Woolf's interval.
- "Is my hospital's AI tool high-risk under the AI Act?" Only if it is a medical device (Annex I), or if it is in a listed area (Annex III). Otherwise the general rules apply. All dates: backup slide 35.
- "Is the FDA guidance final?" No. The page says "Draft Level 1 Guidance, not for implementation", and the comment period closed on 7 April 2025.
- "What does the EMA workplan mandate?" Nothing. It is a plan of work in four dimensions, not a rule. The reflection paper from September 2024 is the document that assigns responsibility to the applicant or licence holder.
- "Does ICH have a guideline on AI in pharmacovigilance?" No. ICH treats AI inside guideline M15 on model-informed drug development, adopted at Step 4 in January 2026.
- "Did the CIOMS report have a public consultation?" Yes. A draft was released for public consultation in May 2025 (Norén et al., Drug Safety 2026, doi:10.1007/s40264-026-01708-z). The final report came out on 4 December 2025.
- "Where are the sources?" In lecture/SOURCES.md in the repository, one row per number, with the DOI or address and the check date.
- "Can I have the slides?" The live deck is one HTML file that opens in any browser and needs no internet. The address is on the last slide.

## Slide by slide

### Slide 1 · AI in Pharmacovigilance

Live note: [00:00] 1 min. Say: four parts. A language model, AI in pharmacovigilance, my prototype on a real thread, then the rules. Every number has a checked source.

Talk track: Welcome. Two sentences on the plan: first what a language model is and why it invents things, then where AI sits in pharmacovigilance today, then my own agent on one real patient thread, and last the rules, bias and privacy. Tell the audience that every number on the slides has a checked source, and that the source list is in lecture/SOURCES.md next to this deck. The title line "2026" is the only text to change if the lecture has an exact date. Say that the agent in part 3 is a demonstration prototype, built for this lecture.

### Slide 2 · Four parts in 43 minutes. Then 14 minutes for questions.

Live note: [01:00] 1 min. Say: part 3 is the centre, one real thread and one real run. The audience can stop me at any time.

Talk track: One minute. Say that part 3 is the centre of the lecture, because it uses a real thread and a real run from this repository. Say that the audience can stop you at any time. Part 1 and part 2 give the vocabulary that part 3 needs: token, hallucination, ICSR, MedDRA, signal, reporting odds ratio.

### Slide 3 · What a language model is, and why it invents things

Live note: [02:00] 30 s. Say: no mathematics. The model picks the next word by probability, and it checks no database.

Talk track: Thirty seconds. No mathematics in this part. The one thing to remember: the model chooses the next word by probability. It does not check a database. Everything else in the part comes from that fact.

### Slide 4 · The model predicts the next token. It does not look up facts.

Live note: [02:30] 90 s. Say: the model picks one of the highest tokens by probability, then the next. Point: "anxious", 41 percent, illustrative. It is no database.

Talk track: Ninety seconds. Read the top row as a sentence from the thread later in the lecture: "I came off the drug and feel". The model computes a probability for every token in its vocabulary, about 50,000 candidates. It picks one of the highest. The probability comes from training, not from a lookup table of facts. The transformer architecture lets each token look at every other token, so "off the drug" changes what comes after "feel". Token: English text is about 1.3 tokens per word. The model sees numbers, not words. Analogy to avoid: do not call it a database or a search engine.

### Slide 5 · Training teaches word patterns. It does not teach what is true.

Live note: [04:00] 90 s. Say: the model learns that "amitriptyline" comes near "10 mg" and "withdrawal". Confidence is a style, not a verification.

Talk track: Ninety seconds. Pre-training: the model learns the statistical structure of language. It does not memorise a textbook. It learns that "amitriptyline" occurs near "10 mg", "sleep" and "withdrawal". That is why it can summarise a forum and why it can also produce a sentence that never happened. Fine-tuning from human feedback (RLHF) makes the output helpful and confident. Confidence is a style, not a verification. Keep this for the next slide: the model has no flag for "I do not know".

### Slide 6 · A hallucination is a sentence that is fluent, confident and false.

Live note: [05:30] 90 s. Say: a better model lowers the rate of invented references and does not remove it. Point: 55 percent, then 18 percent.

Talk track: Ninety seconds. Define hallucination in one line: a fluent, confident, false statement. Walters and Wilder asked ChatGPT-3.5 and GPT-4 for short literature reviews on 42 topics. They checked 636 references in 84 generated papers against databases. 55 percent of the GPT-3.5 references did not exist. For GPT-4 it was 18 percent. Among the references that did exist, 43 percent (GPT-3.5) and 24 percent (GPT-4) had a substantive error: wrong authors, wrong year, wrong journal. Say: a better model lowers the rate. It does not remove it. So check each identifier that a model gives you, in a database such as Crossref or PubMed, before you use it.

### Slide 7 · AI in pharmacovigilance today

Live note: [07:30] 30 s. Say: part 2 gives the vocabulary: report, ICSR, MedDRA, signal. Every fact comes from a regulator or from openFDA.

Talk track: Thirty seconds. Part 2 gives the vocabulary: report, ICSR, MedDRA, signal, reporting odds ratio. Every fact in this part comes from a regulator, ICH, CIOMS or an openFDA count that I computed today.

### Slide 8 · Pharmacovigilance runs on reports: 44 million in VigiBase.

Live note: [08:00] 2 min. Say: most reports start as free text; the scale is the reason for AI. Point: 3,600 new FAERS reports a day. A report is not proof.

Talk track: Two minutes. A report is a story, not a table. Most start as free text: an email, a call centre note, a forum post. The scale is the reason AI is in the room. VigiBase passed 60 million reports processed by its system in October 2025, and held 44.3 million analysis-ready reports at the end of 2025. FAERS adds about 1.3 million reports a year, roughly 3,600 a day, and that was true in 2024 as well as 2025. Say to the clinicians in the room: most of these reports come from people like them, or from patients. Say also the limit of spontaneous reporting: a report is not proof of causation, and under-reporting is the rule. Do not quote a number for under-reporting; I found no primary source for one.

### Slide 9 · One story, four fields, one MedDRA code per event.

Live note: [10:00] 2 min. Walk the diagram: a story becomes four fields, then one code. Say: remember patient, drug, event, time.

Talk track: Two minutes. Walk the diagram left to right. Left: a sentence from a patient or a clinician. Middle: the ICSR fields: an identifiable patient, a suspect or interacting drug, at least one reaction, a time. ICH E2D(R1), adopted at Step 4 in September 2025, says in its own words that an ICSR is "a description of an AE/ADR or other observation in an individual patient at a specific point of time". Right: MedDRA. ICH built it in the late 1990s as one shared terminology. E2B(R3), the electronic format for ICSRs, requires a MedDRA code at the Lowest Level Term for reactions, indications, medical history and causes of death. Only one MedDRA version per report. The code on the slide is the example that the FDA prints in its E2B(R3) implementation guide: Rash, LLT 10378444. Remember the four words for part 3: patient, drug, event, time. The agent in part 3 has fields for three of them and none for time.

### Slide 10 · Today AI reads cases, helps with coding, finds duplicates and ranks signals.

Live note: [11:30] 80 s. Say: a 2019 pilot showed the feasibility, and the regulators use AI themselves. Point: the last card. A person decides.

Talk track: Eighty seconds. The 2019 pilot from a large company is a fair picture of the state of the art: AI extracted data from adverse event source documents and helped judge case validity, and the authors concluded it was feasible. Six years later the picture is wider but not different in kind. EMA's 2025 observatory report says regulators themselves use AI for knowledge mining, personal productivity, process automation and data analysis. The CIOMS report names the same four application areas for industry and vendors: case intake, coding, duplicates and signal management. The last card is the important one for a School of Medicine. CIOMS says that the usefulness of AI in PV requires human decision making. The EMA reflection paper says that the licence holder is responsible for every algorithm in its processes. Do not give the performance numbers from our old summary; they were not sourced.

### Slide 11 · A signal is a hypothesis. The reporting odds ratio ranks it.

Live note: [13:00] 2 min. Say: a signal is a hypothesis, not a finding. Walk the table. Point: 0.87, so no disproportion. Hold the 77 for part 3.

Talk track: Two minutes. Define signal first, in the words of EMA's good pharmacovigilance practice Module IX: information that suggests a new potentially causal association and that justifies verificatory action. A signal is a hypothesis, not a finding. Then the table. The two-by-two table counts reports, not patients. Cell a: reports with amitriptyline and the MedDRA term "drug withdrawal syndrome". Cell b: amitriptyline with any other reaction. Cell c: the term with any other drug. Cell d: everything else. The reporting odds ratio is the odds of the event with the drug divided by the odds of the event with all other drugs. Here it is 0.87 with a confidence interval from 0.70 to 1.09, so no disproportion. Two cautions for the audience. First, one MedDRA term only: withdrawal is also reported as nausea, headache, anxiety and so on, each under its own term. Second, spontaneous reports are confounded by publicity, indication and reporting habits. The next number is for you to hold until part 3: 77 reports in FAERS against 18 posts in one forum thread. The forum is not a counting system. It is an early-warning system.

### Slide 12 · One prototype, one thread, 18 posts

Live note: [15:30] 30 s. Say: one thread, one run, a demonstration prototype. The writers are Poster 1 to Poster 18.

Talk track: Thirty seconds. This part is 16 minutes and uses one thread and one run. The agent is a demonstration prototype, version 0, built for this lecture. The point of the part is what a first prototype already gives and what the next version adds, one improvement per slide. I call the writers Poster 1 to Poster 18. Their names and handles stay out of the lecture, on purpose: that is part of the privacy point in part 4.

### Slide 13 · 18 posts by 14 writers, from January 2020 to November 2025.

Live note: [16:00] 90 s. Point at the map: 7 posts in two days, then 2021, 2022, 2023, 2025. Say: all describe symptoms after a dose drop or after stopping. Read no name.

Talk track: Ninety seconds. Point at the map. Each number is one post. The first seven posts came within two days in January 2020. Then the thread woke up in April 2021, October 2022 and April 2023, and again in November 2025. Fourteen people wrote the 18 posts: posters 3 and 11 are the same person, posters 4, 5 and 7 are one person, and posters 10 and 12 are one person. All of them describe symptoms that started after a dose reduction or after stopping amitriptyline, a tricyclic antidepressant that doctors prescribe at 10 mg for pain, migraine and sleep. The question is the same every time: can such a small dose do this? The red line is for slide 22. Do not read any name from the thread.

### Slide 14 · Fetch, cache, cut at 8000 characters, then ask the model.

Live note: [17:30] 80 s. Walk the six boxes. Say: the fetcher keeps the article text, the cache keeps a copy for 24 hours, my code cuts at 8000.

Talk track: Eighty seconds. Six boxes. One: a list of URLs. Two: the fetcher sends a browser user agent and parses the HTML with a readability library, so only the article text remains. Three: the cache. The URL becomes an MD5 hash, and the file agent/.cache/476f9ca8...json holds the thread. That file is the raw material for the rest of the lecture. Four: the forward method cuts the text at 8000 characters and adds three dots. Five: the model, through the DSPy library, with a ChainOfThought module. Six: a JSON object. The cut in the amber box exists because the model has a limit on input length. I come back to it on slide 22, where it is the fifth improvement.

### Slide 15 · The instruction: for each person, age group, gender, drugs, events, confidence.

Live note: [19:00] 90 s. Read the six fields slowly. Point: the evidence field, the words that support each line. The amber tags name what version 1 adds.

Talk track: Ninety seconds. Read the schema slowly. Age group in six bands. Gender in three values, one of them "unknown". Medications with a name and a dosage. Adverse events with a related medication. A confidence. And an evidence field: the words from the post that support the answer. The evidence field is the best part of the design, because it lets a reviewer check each line against the text in seconds. Now the amber tags. They name the fields that the next version adds: the time of the event, so that the output can say "after stopping"; an interaction between two drugs; a MedDRA term. The next five slides take them one by one. Temperature 0: the output is stable. Stability is good for a demonstration. It says nothing about correctness, which is why a reviewer checks the draft.

### Slide 16 · 8 persons and 33 events, from 14 writers.

Live note: [20:30] 90 s. Say: this is the real output. Point: 8 of 14 writers, 33 events. Five persons say "high"; a confidence is a self-rating.

Talk track: Ninety seconds. This is the real output, in the file example-ouput.md. Eight persons, 33 events in total. The poster column is my own match between the output and the thread; the agent does not give it, but the evidence field makes the match easy. Six writers are not in the output yet. Posters 2, 4 and 6 wrote short answers, a few words each; a second pass over short posts would pick them up. Posters 16, 17 and 18 wrote in November 2025, after the 8000-character cut; slide 22 shows the one-line fix. Five of the eight persons carry the confidence "high". Hold that fact for the next five slides: a confidence score is a self-rating, so a reviewer checks every line.

### Slide 17 · Dose and quoted symptoms are right for all 8 persons.

Live note: [22:00] 60 s. Say: a draft with a quote on every line, the job of version 0. What version 1 adds is in the schema.

Talk track: Sixty seconds. Give the tool its due. The doses are right in all eight persons, and the model wrote "null" for Person 5, where the post gives no dose. The brand name in Poster 15 became "amitriptyline". Every event comes with the sentence that supports it, and the three "unknown" genders are correct. If I had to read 18 posts and write a summary in two minutes, this is a good start, and that is the job of version 0: a draft with quotes. What the next version adds is not in the nouns. It is in the schema: time, interactions, MedDRA, and a clear mark for what the text says and what the model infers.

### Slide 18 · The output keeps the symptoms and not the timing.

Live note: [23:00] 90 s. Read the quote. Say: the feelings came after the dose came down, and the output has no field for time. Next: a time field.

Talk track: Ninety seconds. Read the quote. The person says it in plain words: the feelings came after the dose came down. The prototype keeps the three symptoms and does not keep the one fact that gives them meaning, because the schema has only "event" and "related_medication". Every event in the output has this shape. A pharmacovigilance reviewer would code these as withdrawal symptoms with a time after the last dose, and the product information supports that: the UK SmPC for amitriptyline says that abrupt cessation after prolonged use can cause withdrawal symptoms such as headache, malaise, insomnia and irritability, and that the drug should be withdrawn gradually over several weeks. The improvement is small and clear: one field for the time of the event and one for "after stopping". Why it matters: an adverse reaction on treatment and a withdrawal symptom after treatment are different safety questions, with different signals and different label text. One sentence for the clinicians: a forum about withdrawal is a signal about stopping, not only about the drug.

### Slide 19 · The interaction is in the text and not in the output yet.

Live note: [24:30] 90 s. Read the quote. Say: eight years on the drug, then a blood thinner, then severe symptoms. Point: one drug in the output.

Talk track: Ninety seconds. This is the most clinical sentence in the thread. A patient on amitriptyline for eight years starts an anticoagulant, is told about an interaction, stops the antidepressant at once, and gets severe symptoms. The prototype copied the sentence into its evidence field and then listed one drug. ICH E2D names "at least one suspect or interacting medicinal product" as a minimum for a valid report, and the interacting drug is the field to add. The same pattern repeats: Poster 5 names a second tricyclic, imipramine, Poster 9 names melatonin, and Poster 15 names two other antidepressants. None of them is in the output. Cause: the instruction says "medications the person takes", and the model reads "blood thinners" as a reason, not as a drug. The next version asks for interacting drugs by name. The "high" confidence covers the eight symptoms, not the missing drug. That is a good reminder that a confidence score covers only what the schema asks for.

### Slide 20 · Five genders are inferred. Two age bands do not match the text.

Live note: [26:00] 90 s. Count with the audience: gender stated once, filled five times. Both stated ages land outside their band. Next: "unknown" by default.

Talk track: Ninety seconds. Count with the audience. Gender: the thread states it one time, in Poster 15. The output states it five times. Four are inferences. The model took the gender from the first name that other posters used when they replied. That is reasonable for a summary, and it is not data for a database. Age: the text gives an age twice. Poster 8 was 28 at the first episode and is older now. Poster 15 says "I am a 27 year old male". The output puts both in the 18 to 25 band, which does not match either age. Person 8 has the band off and the confidence "high". The other six age groups have no age in the text at all. Why it matters: demographics drive subgroup analyses, and a database filled with inferred genders will show a false difference between men and women. The fix is in the instruction: "unknown" when the text does not state it, and a separate field for what the model infers. The vocabulary already has "unknown". The next version uses it as the default.

### Slide 21 · The events are free text. A MedDRA coding step comes next.

Live note: [27:30] 80 s. Read "shakes" and "brain zaps". Say: the database compares codes, not words. Next: a coding step, and a coder who confirms.

Talk track: Eighty seconds. Read two or three terms. "Shakes" could be tremor. "Brain zaps" is a patient word for an electric shock sensation. "GI issues" is a sentence, not a diagnosis. None of these strings can be counted with the FAERS terms from slide 11, because the database compares codes, not words. E2B(R3) asks for the reported term and a MedDRA code at the Lowest Level Term, with the MedDRA version, and one version per report. The prototype has no MedDRA dictionary and no instruction to code, so this is the next addition: a coding step that suggests a term for each event. A coder does this in a few minutes per case, and the suggestion saves most of that time. A suggestion is a draft, and the E2B record needs a person who chose the code.

### Slide 22 · The prototype reads 8000 characters. The thread has 9594.

Live note: [29:00] 90 s. Point: red posts 16 to 18, from November 2025. Say: one line of my code, not a limit of the model. The output does not say it.

Talk track: Ninety seconds. The code has one line for this: if the text is longer than 8000 characters, keep the first 8000 and add three dots. The thread is 9594 characters. The bar shows every post to scale. Teal posts went to the model in full. Post 15 went in part, and the part that was cut names escitalopram and sertraline and describes the doctors who found nothing. Posts 16, 17 and 18, all from November 2025, are not in the input. This is not a limit of the model. It is one line in my code, and the next version changes it: a higher limit, or the thread in two parts. The output does not say that something was cut, and the next version should say it. The lesson for any AI tool in pharmacovigilance stays: ask what the tool did not read, and whether it tells you.

### Slide 23 · The prototype drafts. A trained reviewer decides.

Live note: [30:30] 90 s. Say: the machine writes the first page, the reviewer signs it. Point: oversight in proportion to risk. A forum summary is human-in-the-loop.

Talk track: Ninety seconds. This slide sums up the five improvements. The prototype gives speed and a quote for every line. The reviewer gives the fields that the schema does not hold yet and the judgement that an inference is not a fact. CIOMS says that the extent of human oversight should match the risk: high-stakes decisions need a human in the loop, and a stand-alone mode needs more evidence than a checked mode. EMA's guiding principles for its own staff say the same in four lines: safe input of data, critical thinking and cross-checking of outputs, continuous learning, and knowing whom to ask. For the clinicians in the room: this is why pharmacovigilance will need them more, not less. The machine writes the first page. They sign it.

### Slide 24 · Regulation, bias and privacy

Live note: [32:00] 30 s. Say: the rules are principles first, and two items of 2025 have moved since.

Talk track: Thirty seconds. In this part, every date was checked today, 3 December 2026. Two items from 2025 changed: the EU moved its high-risk rules, and the EMA workplan has a successor.

### Slide 25 · Europe has three documents. Its pharmacovigilance guidance is planned for 2027.

Live note: [32:30] 2 min. Say: a workplan, a reflection paper, joint principles. Point: the last row. PV guidance is a Q&A planned for 2027, a plan of work.

Talk track: Two minutes. Start with the workplan. EMA and the heads of the medicines agencies adopted the AI workplan 2024 to 2028 in December 2023. It has four dimensions: guidance and product support, tools and technology, collaboration and training, and experimentation. It was the first plan of its kind and it says the network will update it regularly, which it did: the Network Data Steering Group workplan for 2026 to 2028 now carries the work, and the 2025 AI Observatory report, published in June 2026, reports on progress. The reflection paper from September 2024 is the document for industry: a risk-based approach over the whole lifecycle of a medicine, with more scrutiny when patient risk or regulatory impact is high. January 2026 brought the joint EMA and FDA principles, ten of them, which I show on the next slide in the FDA context. The last row is the status that matters for this audience: the EMA pharmacovigilance guidance is being written as a Q&A, a stakeholder survey ran in May 2026, and the public consultation is planned for spring 2027. Our old summary said the workplan "mandates" validation and monitoring. It does not. It is a plan of work, not a rule.

### Slide 26 · FDA guidance, January 2025: a credibility test. Still a draft.

Live note: [34:30] 2 min. Say: context of use and credibility evidence; more risk needs more evidence. Point: the red card. A draft, not for implementation.

Talk track: Two minutes. The FDA draft guidance of January 2025 proposes one idea: a risk-based credibility assessment framework. Two words carry it. Context of use: the role and the scope of the model for a specific question, for example "extract adverse events from call notes to prepare a case". Credibility: trust in the model's performance for that context, built from evidence. The more the output influences a decision about safety or efficacy, the more evidence the sponsor needs. The guidance names the phases of the lifecycle, and postmarketing, which is where pharmacovigilance lives, is in scope. Status today: still a draft. The FDA page says "Draft Level 1 Guidance, not for implementation", and the comment period closed in April 2025. Our old summary said the guidance makes human oversight mandatory in ICSR processing. It says no such thing. In January 2026 the FDA and EMA published ten shared principles, including a clear context of use, a risk-based approach, a risk-based performance assessment, and life cycle management. The two regulators are saying the same thing in the same words.

### Slide 27 · CIOMS published seven principles for AI in pharmacovigilance in December 2025.

Live note: [36:30] 80 s. Say: seven principles, a framework, not a standard. Point: the test, high stakes and stand-alone. ICH has no guideline on AI in PV.

Talk track: Eighty seconds. CIOMS is the Council for International Organizations of Medical Sciences, the body whose working groups wrote the rules of case reporting that we still use. Its working group XIV on AI in pharmacovigilance began in early 2022, before generative AI was public, and published its report on 4 December 2025. Seven principles, each with points to consider: a risk-based approach, human oversight, validity and robustness, transparency, data privacy, fairness and equity, and governance and accountability. The risk test is simple and useful: is this a high-stakes decision, and does the AI run unchecked? The report is a framework, because the group judged that a technical standard would be out of date before it was printed. On ICH: our old summary cited an "ICH reflection paper on artificial intelligence in pharmacovigilance". There is no such document. ICH treats AI inside its guideline M15 on model-informed drug development, adopted in January 2026, which asks for a question of interest, a context of use, and a model risk. The vocabulary is the same as the FDA's.

### Slide 28 · The EU AI Act applies in stages. Pharmacovigilance is not high-risk.

Live note: [38:00] 90 s. Say: in stages since August 2026. Point: the last row. Pharmacovigilance is not on the high-risk list. One duty reaches us: AI literacy.

Talk track: Ninety seconds. The AI Act entered into force on 1 August 2024 and became applicable on 2 August 2026, in stages. Prohibited practices and the AI literacy duty came first, in February 2025. The rules for general-purpose models came in August 2025. The transparency rules apply since August 2026: a chatbot must say that it is a chatbot, and AI-generated content must be identifiable. Then the change of 2025: the Commission proposed the AI Omnibus in November 2025, the Council agreed in June 2026, and it entered into force on 27 July 2026. It moves the high-risk rules for the listed areas to 2 December 2027 and for AI embedded in regulated products to 2 August 2028. Now the line for this lecture. The high-risk list names biometrics, critical infrastructure, education, employment, access to essential services, law enforcement, migration and justice. Pharmacovigilance is not on it. A case-processing tool for a company is not a high-risk system under the Act. An AI system that is a medical device is high-risk through Annex I, because it sits under the medical device regulation. Our old summary called this "the high-risk classification of pharmacovigilance AI tools under the EU AI Act". That is false. One duty does reach every reader of this deck: AI literacy. Since February 2025, providers and deployers must ensure that their staff can use AI competently. That is a legal reason for this lecture.

### Slide 29 · The bias was in the proxy, not in the model.

Live note: [39:30] 90 s. Say: the algorithm predicted cost instead of need, so Black patients got less help. Point: more than half. In PV the proxy is the report.

Talk track: Eighty seconds. Bias first. The 2019 Science study is the clearest case in medicine: a commercial algorithm guided care for millions of patients, it used health costs as a stand-in for health needs, and because less is spent on Black patients at the same level of need, it cut the number of Black patients flagged for extra care by more than half. The fix was simple: predict needs, not costs. The lesson: the bias was in the proxy, not in the model. In pharmacovigilance the equivalent proxy is the report. Spontaneous reports over-represent some patients and under-report others, and the same holds for forum posts. A tool trained on what people post learns who posts.

### Slide 30 · Privacy leaves through the prompt: no patient text in a public model.

Live note: [41:00] 90 s. Say: public text still holds names, a job, a brand, dates. Poster 1 to 18. Point: no patient text in a public model.

Talk track: Privacy second. This thread is public, and it still holds first names, a profession, a brand name sold in a few countries, and dates. The rule for a lecture, and for a case report, is the same: Poster 1 to Poster 18. Also the rule for the tool: do not paste patient text into a public model. Carlini and colleagues showed in 2021 that a language model can return its training text verbatim, and EMA's guiding principles put "ensuring safe input of data" first.

### Slide 31 · Three things to take home.

Live note: [42:30] 30 s. Read the three lines, then questions to 57:00. If late, skip slides 10 and 27. Answers to expect: lecture/SCRIPT.md.

Talk track: Leave this slide up during the questions, from 43:00 to 57:00. The QR code is the repository URL. The deck, the ledger and the agent code are in the repository under the MIT licence. If someone asks for the slides, point at the live deck line: the deck is one HTML file that opens in any browser and needs no internet. The ledger has the DOI or URL behind every number on the slides.

### Slide 33 · The output table, all 8 persons.

Live note: [Q&A] Backup slide. Not in the talk. Open it for a question.

### Slide 34 · Age and gender, in the text and in the output, all 8 persons.

Live note: [Q&A] Backup slide. Not in the talk. Open it for a question.

### Slide 35 · The EU AI Act, all dates.

Live note: [Q&A] Backup slide. Not in the talk. Open it for a question. It answers: is my hospital's tool high-risk?

### Slide 36 · Definitions, and the arithmetic of the reporting odds ratio.

Live note: [Q&A] Backup slide. Not in the talk. Open it for a question. It answers: how was the 0.87 computed?
