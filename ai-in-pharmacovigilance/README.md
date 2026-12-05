# Artificial Intelligence in Pharmacovigilance: Methods, Evidence and Regulation

## Abstract

Pharmacovigilance runs on reports, and reports arrive faster than people can read
them. VigiBase, the world database of the World Health Organization (WHO)
programme for international drug monitoring, held 44.3 million reports at the end
of 2025 [1,2]. The FDA Adverse Event Reporting System (FAERS)
held 21.1 million reports in October 2026 [3]. Artificial intelligence (AI)
helps with three tasks: reading free text, ranking possible safety signals, and
finding duplicate reports. The evidence for each task comes from different methods.
Text mining extracts adverse events from literature, clinical notes and social
media, with F-scores around 0.8 on public benchmarks [4,5].
Quantitative signal detection is in routine use, and a model that combines several
aspects of the evidence ranks signals better than disproportionality alone
[6,7]. Probabilistic record matching finds duplicate reports,
with a predictive value from 33 to 86 percent, depending on the country
[8]. Large language models (LLMs) extract adverse reactions from
patient posts and write database queries, but they also invent facts and
references [9,10,11]. The regulators in Europe and
the United States ask for a defined context of use, a credibility assessment and an
organisation that is responsible for each model [12,13]. The decision stays
with people [14].

## 1 Introduction

The World Health Organization defines pharmacovigilance as "the science and
activities relating to the detection, assessment, understanding and prevention of
adverse effects or any other medicine/vaccine related problem" [15]. Spontaneous
reports are the base of this work. An individual case safety report (ICSR) is "a
description of an AE/ADR or other observation in an individual patient at a
specific point of time" [16]. A valid report has one adverse event, one suspect
or interacting drug and one identifiable patient [16]. The reactions are coded
with the Medical Dictionary for Regulatory Activities (MedDRA), at its Lowest Level
Term, with one MedDRA version per report [17,18].

The volume is the reason for AI. VigiBase, which the Uppsala Monitoring Centre
runs for the WHO programme, held 44,347,675 reports on 31 December 2025
[1]. FAERS held 21,054,159 reports on the data release of 28 October 2026
[3]. Reporting is also incomplete. Across 37 studies from 12 countries, the
median share of adverse drug reactions (ADRs) that were not reported to a
spontaneous reporting system was 94 percent (interquartile range 82 to 98 percent)
[19]. In a prospective study of 18,820 hospital admissions, 6.5 percent
were related to an ADR, and most of these reactions were definitely or possibly
avoidable [20].

This review covers the methods, the evidence for each method, the regulatory
framework, and the open problems. Every number in the text has a source in the
reference list. The section "How the references were checked" explains the
method.

## 2 Key applications

### 2.1 Case intake and processing

Case processing starts with free text: an email, a call centre note, a literature
report. A pilot at a pharmaceutical company tested the products of three
commercial vendors for adverse event report processing. The result confirmed "the
feasibility of using artificial intelligence-based technology to support extraction
from adverse event source documents and evaluation of case validity" [21].
The Council for International Organizations of Medical Sciences (CIOMS) names signal
management and all aspects of ICSR processing as application areas for AI, and its
report states that the usefulness of AI in pharmacovigilance requires human decision
making [14]. Human oversight can take the form of human-in-the-loop,
human-on-the-loop or human-in-command [22]. The regulators themselves use AI mainly for knowledge mining,
personal productivity and the automation of processes and systems [23].

### 2.2 Text mining of adverse events

Text mining is "the computational process of extracting meaningful information from
large amounts of unstructured text" [24]. Its sources for
pharmacovigilance are biomedical literature, clinical narratives, product labelling,
social media and search logs [24]. A scoping review of social media as a
data source found 11 studies with manual identification of ADRs and 13 studies with
automatic extraction [25]. A methodical review found 22 studies, and only
six of them made their annotations public, which makes it difficult to compare
systems [26]. One public corpus is CADEC, with forum posts annotated for
drugs, adverse effects, symptoms and diseases, linked to SNOMED CT and MedDRA
[27]. ADRMine, a conditional random field model with word cluster features,
reached an F-measure of 0.82 for mentions of ADRs in tweets [4]. A
BERT-based model reached an F1 score of 0.8575 for adverse event words in the
ADE-Corpus-V2 and 0.8127 on annotated tweets from SMM4H [5].

### 2.3 Signal detection

A signal is "information arising from one or multiple sources ... which suggests a
new potentially causal association, or a new aspect of a known association between
an intervention and an event or set of related events ... that is judged to be of
sufficient likelihood to justify verificatory action" [28]. The common measures
of disproportionality are the proportional reporting ratio, the reporting odds
ratio, the information component and the empirical Bayes geometric mean
[29]. In one national database, these measures gave broadly comparable
results when a drug-event combination had four or more reports [30]. A
systematic review up to January 2023 found 93 publications and 31 signal detection
methods in spontaneous reporting systems, each with its own advantages, disadvantages
and scope [31].

vigiRank is a predictive model that adds report quality and content to
disproportionality: the number of informative and recent reports, the number of
reports with a narrative and the geographic spread of reporting. In a
cross-validated evaluation, its area under the curve was 0.775, against 0.736 for
the information component and 0.707 for raw report counts [6]. In
prospective use in VigiBase, 194 initial assessments suggested by vigiRank produced
6 signals (3.1 percent), against 19 signals from 1,592 initial assessments
(1.2 percent) for disproportionality alone [7].

### 2.4 Duplicate detection

Duplicate reports are unlinked records of the same case. They distort statistical
screening and can mislead clinical assessment [8]. vigiMatch is a
probabilistic record matching method that compares the drugs, the reactions, the
patient age and sex, the country and the onset date of two reports. Applied to
VigiBase for reports from 2000 to 2010, it classified 2.5 percent of the reports
with sufficient information as suspected duplicates. National centres confirmed 86
percent of the suspected duplicates in the United Kingdom, 64 percent in Denmark
and 33 percent in Spain [8]. A later version replaced the record
linkage with support vector machines, added country-specific reporting rates and
dates from free text, and trained separate classifiers for drugs and vaccines. Its
precision was 92 percent for vaccines and 54 percent for drugs, against 41 percent
for the earlier method. Its recall ranged from 80 to 85 percent for vaccines and
from 40 to 86 percent for drugs [32]. The Uppsala Monitoring Centre
describes vigiMatch as a machine learning model that predicts suspected duplicates,
not confirmed duplicates [33].

### 2.5 Causality assessment

Causality assessment decides how probably a drug caused a reaction. The method of
Naranjo et al. scores ten questions with weighted answers and assigns the reaction
to one of four categories: definite, probable, possible or doubtful. Without such a
method, two physicians and four pharmacists agreed on only 38 to 63 percent of 63
test cases. With the scale, their agreement was 83 to 92 percent [34].
An AI system that scores causality therefore needs a defined method, a defined
context of use and a credibility assessment, in the way the regulators describe
[13,12].

### 2.6 Large language models

LLMs answer free-text questions without training for the specific task. They are
already in use in biomedical settings, with "impressive but mixed results"
[35]. For pharmacovigilance, two results show the present
position. In a benchmark of six LLMs on CADEC and SMM4H, a fine-tuned GPT-4o-mini
reached a relaxed F1 score of 79.06 percent on CADEC and 66.80 percent on SMM4H.
With five examples in the prompt, and no fine-tuning, it reached 65.57 percent and
49.34 percent [9]. For database work, GPT-4 with a document that
describes the business context converted natural language questions into correct
SQL queries in 78.3 percent of the cases, against 8.3 percent with the database
schema alone [10].

The limits are known. "LLMs are prone to hallucination, generating plausible yet
nonfactual content" [36]. Walters and Wilder asked ChatGPT-3.5 and GPT-4
for short literature reviews on 42 topics. Of the 636 citations in the 84 papers,
55 percent of the GPT-3.5 citations and 18 percent of the GPT-4 citations were
fabricated. Of the citations that led to a real paper, 43 percent and 24 percent
had a substantive error [11]. Four commercial LLMs all gave examples of
race-based medicine in a test with nine questions, and their answers were not
consistent when the question was repeated [37].

## 3 Technologies and methods

| Technology | What it does | Example in pharmacovigilance | Sources |
|---|---|---|---|
| Text mining and natural language processing | Finds mentions of drugs, events and demographics in free text | ADRMine, F-measure 0.82 on tweets; a BERT model, F1 0.86 on ADE-Corpus-V2 | [4,5] |
| Disproportionality analysis | Compares the reporting of a drug-event pair with the rest of the database | Proportional reporting ratio, reporting odds ratio, information component, empirical Bayes geometric mean | [29,30] |
| Predictive ranking models | Combine several aspects of the evidence in one score | vigiRank | [6,7] |
| Probabilistic record matching and classifiers | Compare pairs of reports and give a match score | vigiMatch | [8,32] |
| Large language models | Read and write text, answer questions, write queries | ADR extraction on CADEC and SMM4H; natural language to SQL | [9,10] |
| Explainable AI | Explains one prediction, or attributes a prediction to its input features | LIME; SHAP | [38,39] |
| Federated learning | Trains one model across sites and moves no data between them | Proposed for health data in general | [40] |

LIME explains the prediction of any classifier with a simple local model
[38]. SHAP attributes a prediction to each input feature
[39]. Rieke et al. describe how federated learning can resolve the
conflict between data access and privacy in digital health [40]. I found no
peer-reviewed evaluation of federated learning in pharmacovigilance, so this review
makes no claim about its performance there.

## 4 Regulatory framework

The European Medicines Agency (EMA) and the Heads of Medicines Agencies adopted a
workplan for AI in medicines regulation in December 2023 [41]. The reflection
paper on the use of AI in the medicinal product lifecycle, dated 9 September 2024,
states that "it is the responsibility of the clinical trial sponsor, marketing
authorisation applicant/holder or manufacturer to ensure that all algorithms,
models, datasets, and data processing pipelines used are fit for purpose"
[12]. The guiding principles on LLMs, dated 29 August 2024, ask the staff of
the regulatory network to ensure a safe input of data, to apply critical thinking
and to cross-check the outputs, and to learn continuously [42]. In January
2026, EMA and the FDA published ten guiding principles of good AI practice in drug
development [43].

The draft guidance of the FDA from January 2025 is marked as a draft that is "Not for
Implementation". It proposes a risk-based credibility assessment framework, and its
second step is to "define the context of use for the AI model" [13]. The report
of CIOMS Working Group XIV, published in December 2025, sets seven guiding
principles for AI in pharmacovigilance: a risk-based approach, human oversight,
validity and robustness, transparency, data privacy, fairness and equity, and
governance and accountability [22,14].

I found no guideline of the International Council for Harmonisation (ICH) on AI
in pharmacovigilance on 5 December 2026. Its guideline M15 on model-informed drug
development was adopted at Step 4, as ICH announced on 9 February 2026 [44]. The ICH guidelines E2D(R1) and E2B(R3) define the
content and the electronic transmission of ICSRs [16,17].

In the European Union, the AI Act is Regulation (EU) 2024/1689. It entered into
force on 1 August 2024 and applies from 2 August 2026, in stages. Pharmacovigilance
is not on its list of high-risk uses [45]. The General Data Protection
Regulation, Regulation (EU) 2016/679, applies to patient data in reports [46].

## 5 Case studies

vigiRank has been in use for signal detection in VigiBase since at least 2014
[7]. In its first prospective evaluation it produced a higher share of signals per initial
assessment than disproportionality alone [7]. vigiMatch is in routine use
for duplicate detection in VigiBase and is the first statistical method for this
task that was deployed at scale [32,33]. A pilot with three vendors
showed that AI can support the extraction of adverse events from source documents
and the evaluation of case validity [21]. LLMs can write correct SQL
queries for a safety database when they receive a document with the business context
[10]. On social media, sequence labeling and BERT models find mentions of
adverse reactions in informal text with F-scores around 0.8 [4,5].

## 6 Challenges

Reporting is incomplete, with a median under-reporting of 94 percent across 37
studies [19]. The methods for signal detection are many, and the choice of
a method depends on the purpose, the database size, the drug and the event
[31]. Annotated data for text mining is scarce [26].

Bias enters with the data. A widely used health algorithm predicted health costs
instead of illness, and at a given risk score Black patients were considerably
sicker than White patients. With a corrected label, the share of Black patients who
would receive additional help rose from 17.7 to 46.5 percent [47]. LLMs
repeat race-based medicine [37].

Many models are "mostly black boxes" [38]. LIME and SHAP give local
explanations and feature attributions [38,39], but an
explanation is not a validation. The regulators therefore ask for a context of use
and a credibility assessment [13,12].

LLMs fabricate content, including references [36,11]. Patient
text in a prompt can also leave the organisation. The EMA principles answer this
with a safe input of data and with the cross-checking of outputs [42], and
the law sets the frame [46].

## 7 Future directions

LLMs will take over more of the reading and the drafting in case processing, with a
trained reviewer who decides [14,35]. Their output needs a
source for each statement, because the format of the output tells nothing about its
truth [11]. Ranking models that use the content of reports perform better
than counts alone [6], and classifiers for duplicate detection continue to
improve [32]. Federated learning is a proposal for data that cannot move
between sites [40]. For each method, the evaluation must state the context
of use [13].

## 8 Conclusion

AI reads text, ranks signals and finds duplicates in pharmacovigilance, with
measured results for each task. It does not decide. The regulators assign the
responsibility for every algorithm, model and data pipeline to the applicant or the
licence holder [12], and the CIOMS report requires human decision making
[14]. The rule for the reader is the same as the rule for the regulator: check
the identifier, not the sentence.

## References

1. Uppsala Monitoring Centre. UMC annual report 2025. https://who-umc.org/media/dagdu3sx/umc-annualreport2025.pdf
2. Lindquist M. VigiBase, the WHO Global ICSR Database System: basic facts. Drug Inf J. 2008;42(5):409-419. doi:10.1177/009286150804200501
3. U.S. Food and Drug Administration. openFDA: drug adverse events API. https://open.fda.gov/apis/drug/event/ (data release of 28 October 2026)
4. Nikfarjam A, Sarker A, O'Connor K, Ginn R, Gonzalez G. Pharmacovigilance from social media: mining adverse drug reaction mentions using sequence labeling with word embedding cluster features. J Am Med Inform Assoc. 2015;22(3):671-681. doi:10.1093/jamia/ocu041
5. Dong F, Guo W, Liu J, Patterson TA, Hong H. BERT-based language model for accurate drug adverse event extraction from social media: implementation, evaluation, and contributions to pharmacovigilance practices. Front Public Health. 2024;12:1392180. doi:10.3389/fpubh.2024.1392180
6. Caster O, Juhlin K, Watson S, Norén GN. Improved statistical signal detection in pharmacovigilance by combining multiple strength-of-evidence aspects in vigiRank. Drug Saf. 2014;37(8):617-628. doi:10.1007/s40264-014-0204-5
7. Caster O, Sandberg L, Bergvall T, Watson S, Norén GN. vigiRank for statistical signal detection in pharmacovigilance: first results from prospective real-world use. Pharmacoepidemiol Drug Saf. 2017;26(8):1006-1010. doi:10.1002/pds.4247
8. Tregunno PM, Fink DB, Fernandez-Fernandez C, Lázaro-Bengoa E, Norén GN. Performance of probabilistic method to detect duplicate individual case safety reports. Drug Saf. 2014;37(4):249-258. doi:10.1007/s40264-014-0146-y
9. Elbiach O, Grissette H, Nfaoui EH. Benchmarking large language models for adverse drug reaction extraction in social media and clinical texts. Results Eng. 2025;28:107362. doi:10.1016/j.rineng.2025.107362
10. Painter JL, Chalamalasetti VR, Kassekert R, Bate A. Automating pharmacovigilance evidence generation: using large language models to produce context-aware structured query language. JAMIA Open. 2025;8(1):ooaf003. doi:10.1093/jamiaopen/ooaf003
11. Walters WH, Wilder EI. Fabrication and errors in the bibliographic citations generated by ChatGPT. Sci Rep. 2023;13(1):14045. doi:10.1038/s41598-023-41032-5
12. European Medicines Agency. Reflection paper on the use of artificial intelligence (AI) in the medicinal product lifecycle. EMA/CHMP/CVMP/83833/2023. 9 September 2024. https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf
13. U.S. Food and Drug Administration. Considerations for the use of artificial intelligence to support regulatory decision-making for drug and biological products. Draft guidance for industry and other interested parties. January 2025. https://www.fda.gov/media/184830/download
14. Council for International Organizations of Medical Sciences. Artificial intelligence in pharmacovigilance. Report of the CIOMS Working Group XIV. Geneva: CIOMS; 2025. doi:10.56759/cdob6397. https://cioms.ch/artificial-intelligence-inpv/
15. World Health Organization. Pharmacovigilance [web page]. https://www.who.int/teams/regulation-prequalification/regulation-and-safety/pharmacovigilance
16. International Council for Harmonisation. ICH harmonised guideline: post-approval safety data: definitions and standards for management and reporting of individual case safety reports E2D(R1). Step 4, 15 September 2025. https://ich.org/wp-content/uploads/2026/10/ICH_E2DR1_Step4_FinalGuideline_2025_0819.pdf
17. ICH E2B Implementation Working Group. Implementation guide for electronic transmission of individual case safety reports (ICSRs): E2B(R3) data elements and message specification. Version 5.03, 18 July 2025. https://database.ich.org/sites/default/files/ICH_E2B%28R3%29_EWG_IWG_ICSR_Implementation_Guide_%28QA%20integration%29_Step3_2025_0718_Assembly_Approved_0.pdf
18. MedDRA. MedDRA basics [web page]. https://www.meddra.org/basics
19. Hazell L, Shakir SAW. Under-reporting of adverse drug reactions. Drug Saf. 2006;29(5):385-396. doi:10.2165/00002018-200629050-00003
20. Pirmohamed M, James S, Meakin S, Green C, Scott AK, Walley TJ, et al. Adverse drug reactions as cause of admission to hospital: prospective analysis of 18 820 patients. BMJ. 2004;329(7456):15-19. doi:10.1136/bmj.329.7456.15
21. Schmider J, Kumar K, LaForest C, Swankoski B, Naim K, Caubel PM. Innovation in pharmacovigilance: use of artificial intelligence in adverse event case processing. Clin Pharmacol Ther. 2019;105(4):954-961. doi:10.1002/cpt.1255
22. Norén GN, Durand J, Kara V, MacEntee Pileggi E, Carroll H, Hill S, et al. Artificial intelligence in pharmacovigilance: guiding principles from the CIOMS Working Group XIV. Drug Saf. 2026;49(12):1557-1566. doi:10.1007/s40264-026-01708-z
23. European Medicines Agency. 2025 AI Observatory report. EMA/67888/2026. 2026. https://www.ema.europa.eu/en/documents/report/2025-ai-observatory-report_en.pdf
24. Harpaz R, Callahan A, Tamang S, Low Y, Odgers D, Finlayson S, et al. Text mining for adverse drug events: the promise, challenges, and state of the art. Drug Saf. 2014;37(10):777-790. doi:10.1007/s40264-014-0218-z
25. Lardon J, Abdellaoui R, Bellet F, Asfari H, Souvignet J, Texier N, et al. Adverse drug reaction identification and extraction in social media: a scoping review. J Med Internet Res. 2015;17(7):e171. doi:10.2196/jmir.4304
26. Sarker A, Ginn R, Nikfarjam A, O'Connor K, Smith K, Jayaraman S, et al. Utilizing social media data for pharmacovigilance: a review. J Biomed Inform. 2015;54:202-212. doi:10.1016/j.jbi.2015.02.004
27. Karimi S, Metke-Jimenez A, Kemp M, Wang C. Cadec: a corpus of adverse drug event annotations. J Biomed Inform. 2015;55:73-81. doi:10.1016/j.jbi.2015.03.010
28. European Medicines Agency. Guideline on good pharmacovigilance practices (GVP): Module IX: signal management (Rev 2). EMA/827661/2011 Rev 2. 23 November 2026. https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-good-pharmacovigilance-practices-gvp-module-ix-signal-management-rev-2_en.pdf
29. Bate A, Evans SJW. Quantitative signal detection using spontaneous ADR reporting. Pharmacoepidemiol Drug Saf. 2009;18(6):427-436. doi:10.1002/pds.1742
30. van Puijenbroek EP, Bate A, Leufkens HGM, Lindquist M, Orre R, Egberts ACG. A comparison of measures of disproportionality for signal detection in spontaneous reporting systems for adverse drug reactions. Pharmacoepidemiol Drug Saf. 2002;11(1):3-10. doi:10.1002/pds.668
31. Jiao X, Pu L, Lan S, Li H, Zeng L, Wang H, et al. Adverse drug reaction signal detection methods in spontaneous reporting system: a systematic review. Pharmacoepidemiol Drug Saf. 2024;33(3):e5768. doi:10.1002/pds.5768
32. Barrett JW, Erlanson N, Félix China J, Norén GN. A scalable predictive modeling approach to duplicate detection in pharmacovigilance: algorithm development and validation study. JMIR AI. 2026;5:e95282. doi:10.2196/95282
33. Uppsala Monitoring Centre. Deduplication through vigiMatch [web page]. https://support.who-umc.org/vigilyze/algorithms-used-in-vigilyze/deduplication-through-vigimatch
34. Naranjo CA, Busto U, Sellers EM, Sandor P, Ruiz I, Roberts EA, et al. A method for estimating the probability of adverse drug reactions. Clin Pharmacol Ther. 1981;30(2):239-245. doi:10.1038/clpt.1981.154
35. Thirunavukarasu AJ, Ting DSJ, Elangovan K, Gutierrez L, Tan TF, Ting DSW. Large language models in medicine. Nat Med. 2023;29(8):1930-1940. doi:10.1038/s41591-023-02448-8
36. Huang L, Yu W, Ma W, Zhong W, Feng Z, Wang H, et al. A survey on hallucination in large language models: principles, taxonomy, challenges, and open questions. ACM Trans Inf Syst. 2025;43(2):1-55. doi:10.1145/3703155
37. Omiye JA, Lester JC, Spichak S, Rotemberg V, Daneshjou R. Large language models propagate race-based medicine. npj Digit Med. 2023;6(1):195. doi:10.1038/s41746-023-00939-z
38. Ribeiro MT, Singh S, Guestrin C. "Why should I trust you?": explaining the predictions of any classifier. In: Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. 2016. p. 1135-1144. doi:10.1145/2939672.2939778
39. Lundberg SM, Lee S-I. A unified approach to interpreting model predictions. arXiv:1705.07874. 2017. https://arxiv.org/abs/1705.07874
40. Rieke N, Hancox J, Li W, Milletarì F, Roth HR, Albarqouni S, et al. The future of digital health with federated learning. npj Digit Med. 2020;3:119. doi:10.1038/s41746-020-00323-1
41. European Medicines Agency. Artificial intelligence workplan to guide use of AI in medicines regulation. News, 18 December 2023. https://www.ema.europa.eu/en/news/artificial-intelligence-workplan-guide-use-ai-medicines-regulation
42. European Medicines Agency. Guiding principles on the use of large language models in regulatory science and for medicines regulatory activities. 29 August 2024. https://www.ema.europa.eu/en/documents/other/guiding-principles-use-large-language-models-regulatory-science-medicines-regulatory-activities_en.pdf
43. European Medicines Agency, U.S. Food and Drug Administration. Guiding principles of good AI practice in drug development. January 2026. https://www.ema.europa.eu/en/documents/other/guiding-principles-good-ai-practice-drug-development_en.pdf
44. International Council for Harmonisation. Harmonised ICH M15 guideline: general principles for model-informed drug development, adopted. News, 9 February 2026. https://ich.org/harmonised-ich-m15-guideline-general-principles-model-informed-drug-development-adopted/
45. European Commission. AI Act [web page]. Regulation (EU) 2024/1689. https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
46. European Commission. Data protection in the EU [web page]. Regulation (EU) 2016/679 (General Data Protection Regulation). https://commission.europa.eu/law/law-topic/data-protection/data-protection-eu_en
47. Obermeyer Z, Powers B, Vogeli C, Mullainathan S. Dissecting racial bias in an algorithm used to manage the health of populations. Science. 2019;366(6464):447-453. doi:10.1126/science.aax2342

## How the references were checked

I checked every reference on 5 December 2026. For each DOI, I requested the record
of the Crossref API (`https://api.crossref.org/works/<DOI>`). The title, the
authors, the journal, the year, the volume and the pages in the list are the ones
that Crossref returns. For each web address, I requested the page or the file and
read the title of the document. A status code alone was not accepted as proof. I
read the abstract of each paper for each number that the text cites. Four DOI links
on the sites of Wiley, Science and the ACM refuse an automated request with the
status 403. The DOIs are registered, and the links open in a browser.

## Correction

The first version of this file, from December 2025, cited 13 references. Six of
its eight DOIs were not registered, and two belonged to other papers. Four of its
five web addresses led to an error page, and the fifth led to a different document
of the same organisation. The numbers in that text had no source. This version
replaces the text and the reference list. The file `lecture/SOURCES.md` in this
repository records the checks of the first version.

