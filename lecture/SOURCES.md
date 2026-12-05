# Sources for the lecture deck

One row per number and per claim on the slides. The check date is 2026-12-03 for
every row, unless the row says otherwise. DOIs were checked with
`https://api.crossref.org/works/<DOI>`. URLs were checked with an HTTP GET and
must return 200. Numbers from `openFDA` were pulled from the API on the check
date, from the data release of 2026-10-28.

The deck: `lecture/index.html`. Live:
https://dspachos.github.io/ai-in-pharmacovigilance/lecture/

## Part 1. What a language model is

| Slide | Claim or number | Source | Result |
|---|---|---|---|
| 3 | A model that predicts words cannot tell a true sentence from a false one | doi:10.1145/3703155 | Crossref 200. Huang et al., ACM Transactions on Information Systems 43(2), 2025 |
| 4 | A language model predicts the next token from a probability over its vocabulary; the chosen token joins the input | `how-llms-work/README.md` in this repository | Repository file |
| 4 | Transformer architecture and attention | https://arxiv.org/abs/1706.03762 | 200. Vaswani et al., 2017 |
| 4 | Token: a piece of text read or written as one unit | `how-llms-work/README.md` | Repository file |
| 4 | Candidate probabilities in the chart | None | Illustrative numbers, labelled on the slide and in the notes |
| 5 | Pre-training learns the statistical structure of language; fine-tuning with human feedback teaches instruction following | `how-llms-work/README.md` | Repository file |
| 6 | "LLMs are prone to hallucination, generating plausible yet nonfactual content" | doi:10.1145/3703155 | Crossref 200. The abstract has this sentence |
| 6 | 42 topics, 84 papers, 636 citations checked | doi:10.1038/s41598-023-41032-5 | Crossref 200. Walters and Wilder, Scientific Reports 13, 7 Sep 2023. Numbers from the abstract |
| 6 | 55 percent of GPT-3.5 citations fabricated | doi:10.1038/s41598-023-41032-5 | Abstract |
| 6 | 18 percent of GPT-4 citations fabricated | doi:10.1038/s41598-023-41032-5 | Abstract |
| 6 | 43 percent of real GPT-3.5 citations with a substantive error; 24 percent for GPT-4 (notes) | doi:10.1038/s41598-023-41032-5 | Abstract |
| 7 | The old reference list has 13 entries | `ai-in-pharmacovigilance/README.md` | Counted |
| 7 | doi:10.1002/cpt.2745 resolves to "Safety and Dosing Study of a Cholecystokinin Receptor Antagonist in Non-alcoholic Steatohepatitis", Rabiee et al., 2022, not to Schmider et al. | https://api.crossref.org/works/10.1002/cpt.2745 | Crossref 200. Other paper |
| 7 | doi:10.1002/pds.5872 resolves to "A Dynamic Prognostic Model for Identifying Vulnerable COVID-19 Patients at High Risk of Rapid Deterioration", Anand et al., 2024, not to Ventola | https://api.crossref.org/works/10.1002/pds.5872 | Crossref 200. Other paper |
| 7 | doi:10.1007/s40264-024-01412-8 is not registered | https://api.crossref.org/works/10.1007/s40264-024-01412-8 | 404 |
| 7 | doi:10.1007/s40264-024-01435-1 is not registered | https://api.crossref.org/works/10.1007/s40264-024-01435-1 | 404 |
| 7 | doi:10.1007/s40264-025-01489-x is not registered | https://api.crossref.org/works/10.1007/s40264-025-01489-x | 404 |
| 7 | doi:10.1002/pds.5921 is not registered | https://api.crossref.org/works/10.1002/pds.5921 | 404 |
| 7 | doi:10.1001/jamanetworkopen.2025.3891 is not registered | https://api.crossref.org/works/10.1001/jamanetworkopen.2025.3891 | 404 |
| 7 | doi:10.3389/fphar.2025.1389472 is not registered | https://api.crossref.org/works/10.3389/fphar.2025.1389472 | 404 |
| 7 | URL https://www.fda.gov/media/184512/download | Same URL | 200 |
| 7 | URL https://www.ema.europa.eu/en/documents/other/artificial-intelligence-medicines-regulation-ema-workplan-2024-2028_en.pdf | Same URL | 404 |
| 7 | URL https://cioms.ch/wp-content/uploads/2025/07/CIOMS-WG-XIV-AI-in-PV-Report-2025.pdf | Same URL | 404 |
| 7 | URL https://umc.who.int/publications/vigimatch-ml-2025 | Same URL | No response (curl code 000) |
| 7 | URL https://ich.org/page/artificial-intelligence | Same URL | 404 |

## Part 2. AI in pharmacovigilance today

| Slide | Claim or number | Source | Result |
|---|---|---|---|
| 9 | VigiBase held 44,347,675 reports on 31 December 2025 | https://who-umc.org/media/dagdu3sx/umc-annualreport2025.pdf | 200. UMC Annual Report 2025 |
| 9 | 8,209,011 reports (18.5 percent) from low- and middle-income countries | Same report | 200 |
| 9 | 3.2 million medicine reports and 226,000 vaccine reports received in 2025 (notes) | Same report | 200 |
| 9 | 60 million reports processed by the VigiBase processing system, October 2025 (notes) | Same report | 200 |
| 9 | FAERS holds 21,054,159 reports | https://api.fda.gov/drug/event.json?limit=1 | `meta.results.total` = 21054159, `last_updated` 2026-10-28 |
| 9 | FAERS received 1,307,794 reports in 2025 | https://api.fda.gov/drug/event.json?search=receivedate:%5B20250101+TO+20251231%5D&limit=1 | `meta.results.total` = 1307794 |
| 9 | About 3,600 reports a day | Computed: 1,307,794 / 365 = 3,583 | Computed |
| 9 | FAERS received 1,319,106 reports in 2024 (notes) | Same query with the 2024 dates | `meta.results.total` = 1319106 |
| 9 | VigiBase: the WHO global database of adverse event reports for medicines and vaccines, run by the Uppsala Monitoring Centre | https://who-umc.org/media/dagdu3sx/umc-annualreport2025.pdf | 200 |
| 9 | FAERS: the FDA database of adverse event and medication error reports submitted to FDA | https://open.fda.gov/apis/drug/event/ | 200 |
| 10 | "An ICSR is a description of an AE/ADR or other observation in an individual patient at a specific point of time" | https://ich.org/wp-content/uploads/2026/10/ICH_E2DR1_Step4_FinalGuideline_2025_0819.pdf | 200. ICH E2D(R1), Step 4, 15 Sep 2025, section 2.2 |
| 10 | Minimum criteria: one AE/ADR, one suspect or interacting medicinal product, one identifiable patient | Same PDF | Section 2.2 |
| 10 | E2B(R3) requires MedDRA coding at the Lowest Level Term for reactions, indications, medical history and causes of death; one MedDRA version per ICSR | https://database.ich.org/sites/default/files/ICH_E2B%28R3%29_EWG_IWG_ICSR_Implementation_Guide_%28QA%20integration%29_Step3_2025_0718_Assembly_Approved_0.pdf | 200. Implementation Guide v5.03, 18 Jul 2025, section 3.2.1.2 and Table 2 |
| 10 | Rash, LLT 10378444 | https://www.fda.gov/media/98536/download | 200. FDA Regional Implementation Guide for E2B(R3), section 4.2.2 |
| 10 | MedDRA: a standardised medical terminology first developed by ICH in the late 1990s | https://www.ich.org/page/meddra | 200 |
| 10 | MedDRA codes every event so databases can compare it | https://www.meddra.org/basics | 200 |
| 11 | A pilot showed AI can support extraction from adverse event source documents and the evaluation of case validity | doi:10.1002/cpt.1255 | Crossref 200. Schmider et al., Clinical Pharmacology & Therapeutics 105(4):954-961, 2019 (online 11 Dec 2018) |
| 11 | Regulators use AI for knowledge mining, personal productivity, process and system automation, and data handling and analysis | https://www.ema.europa.eu/en/documents/report/2025-ai-observatory-report_en.pdf | 200. 2025 AI Observatory report, EMA/67888/2026, published June 2026 |
| 11 | Application areas include signal management and all aspects of ICSR processing | doi:10.56759/cdob6397 | Crossref 200. CIOMS Working Group XIV report, Geneva 2025, published 4 Dec 2025 |
| 11 | The usefulness of AI in PV requires human decision making | doi:10.56759/cdob6397 | Report preface |
| 11 | The licence holder is responsible for every algorithm, model and data pipeline in its processes | https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf | 200. EMA/CHMP/CVMP/83833/2023, adopted September 2024 |
| 12 | Signal: information from one or more sources that suggests a new potentially causal association, or a new aspect of a known one, judged of sufficient likelihood to justify verificatory action | https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-good-pharmacovigilance-practices-gvp-module-ix-signal-management-rev-1_en.pdf | 200. GVP Module IX, Rev 1, definitions |
| 12 | The reporting odds ratio is a measure of disproportionality in a spontaneous reporting database | doi:10.1002/pds.668 | Crossref 200. van Puijenbroek et al., Pharmacoepidemiology and Drug Safety 11(1):3-10, 2002 |
| 12 | Reports with amitriptyline and "Drug withdrawal syndrome": 77 | https://api.fda.gov/drug/event.json?search=patient.drug.openfda.substance_name:%22AMITRIPTYLINE%22%20AND%20patient.reaction.reactionmeddrapt:%22DRUG%20WITHDRAWAL%20SYNDROME%22&limit=1 | `meta.results.total` = 77 |
| 12 | Reports with amitriptyline: 18,085 | Same API, `substance_name:"AMITRIPTYLINE"` only | 18085 |
| 12 | Reports with "Drug withdrawal syndrome": 102,534 | Same API, `reactionmeddrapt:"DRUG WITHDRAWAL SYNDROME"` only | 102534 |
| 12 | Cell b = 18,008; cell c = 102,457; cell d = 20,933,617 | Computed from the four totals above | Computed |
| 12 | ROR = 0.87, 95 percent confidence interval 0.70 to 1.09 | Computed: (77/18,008) / (102,457/20,933,617); Woolf's method for the interval | Computed |

## Part 3. One prototype, one thread

| Slide | Claim or number | Source | Result |
|---|---|---|---|
| 14 | The thread has 18 posts by 14 writers, from 7 January 2020 to 30 November 2025 | `agent/.cache/476f9ca82c91070217ce08452c32ff20.json` (not tracked in git), fetched 2025-12-11 17:33 UTC. Page: https://community.patient.info/t/amitriptyline-withdrawal-symptoms/724302 | Page 200. Content length 9594 characters |
| 14 | Posts per year: 9 in 2020, 4 in 2021, 1 in 2022, 1 in 2023, 0 in 2024, 3 in 2025 | Same cache file | Counted from the 18 post headers |
| 14 | Posters 3 and 11, posters 4, 5 and 7, and posters 10 and 12 are the same writers (handles compared, not shown) | Same cache file | Compared |
| 14 | Post 1 quote | Same cache file | Verbatim, end trimmed |
| 14 | Live thread re-checked on 2026-12-04: still 18 posts, last posted 2025-11-30, same text as the cache | https://community.patient.info/t/amitriptyline-withdrawal-symptoms/724302.json | 200. `posts_count` 18, `highest_post_number` 18 |
| 15 | The fetcher sends a browser user agent and parses the page with a readability library | `agent/fetcher.py:101`, `agent/fetcher.py:7` | Repository file |
| 15 | The cache stores one JSON file per URL, named by the MD5 of the URL, with a 24 hour validity | `agent/cache.py:42`, `agent/fetcher.py:16` | Repository file |
| 15 | The forward method keeps the first 8000 characters and adds three dots | `agent/main.py:107` | Repository file |
| 15 | Model call with temperature 0.0 and max_tokens 4000 | `agent/main.py:42` | Repository file |
| 15 | DSPy with a ChainOfThought module | `agent/main.py:100`, `agent/pyproject.toml:9` (dspy-ai) | Repository file |
| 16 | The signature: age group in six bands, gender in three values, medications with name and dosage, adverse events with a related medication, confidence, evidence | `agent/main.py:68` | Repository file |
| 17 | 8 persons and 33 events; events per person 3, 8, 4, 1, 2, 4, 5, 6; confidence as in the table | `agent/example-ouput.md` | Repository file |
| 17 | Six writers never extracted: Posters 2, 4, 6, 16, 17, 18 | `agent/example-ouput.md` compared with the cache file | Compared |
| 18 | All 8 doses match the text; Person 5 has no dose in the text and "null" in the output; Poster 15's brand name became the active substance | `agent/example-ouput.md` compared with the cache file | Compared |
| 18 | All 33 events carry an evidence quote; 3 of 8 genders are "unknown" where the text has none | Same comparison | Compared |
| 18 | Laroxyl, the brand name in post 15, is amitriptyline (Laroxyl 25 mg tablet contains amitriptyline 25 mg) | https://base-donnees-publique.medicaments.gouv.fr/medicament/65892928/extrait | 200 on 2026-12-04. French public medicines database |
| 19 | Post 1 quote and the Person 1 output | Cache file; `agent/example-ouput.md` | Verbatim |
| 19 | An ICSR has a specific point of time | https://ich.org/wp-content/uploads/2026/10/ICH_E2DR1_Step4_FinalGuideline_2025_0819.pdf | 200. Section 2.2 |
| 19 | Abrupt cessation after prolonged administration can cause withdrawal symptoms such as headache, malaise, insomnia and irritability; withdraw gradually over several weeks | https://www.medicines.org.uk/emc/product/10849/smpc | 200. Amitriptyline 10 mg film-coated tablets, sections 4.2 and 4.4, last updated 6 Jun 2025 |
| 20 | Post 3 quote and the Person 2 output | Cache file; `agent/example-ouput.md` | Verbatim |
| 20 | Minimum criterion: at least one suspect or interacting medicinal product | https://ich.org/wp-content/uploads/2026/10/ICH_E2DR1_Step4_FinalGuideline_2025_0819.pdf | 200. Section 2.2 |
| 20 | Other medicines named in the thread and missing from the output: imipramine (Poster 5), melatonin (Poster 9), escitalopram and sertraline (Poster 15) | Cache file | Read |
| 21 | Ages and genders stated in the text: age twice (28, 27), gender once (male). Output fills 5 genders (4 guessed) and 8 age groups (2 contradict the text) | `agent/example-ouput.md` compared with the cache file | Compared |
| 22 | Event terms quoted on the slide | `agent/example-ouput.md` | Verbatim |
| 22 | E2B(R3) reaction: reported term, MedDRA code at the Lowest Level Term, MedDRA version, one version per report | https://database.ich.org/sites/default/files/ICH_E2B%28R3%29_EWG_IWG_ICSR_Implementation_Guide_%28QA%20integration%29_Step3_2025_0718_Assembly_Approved_0.pdf | 200. Section 3.2.1.2, element E.i.2.1 |
| 23 | Cut at 8000 characters | `agent/main.py:107` | Repository file |
| 23 | Thread content 9594 characters; post 15 starts at character 6782 and ends at 8950; posts 16, 17, 18 start at 8951, 9281, 9423 | Cache file | Counted |
| 23 | The model saw 11 of the 14 writers | Computed: the writers of posts 1 to 15 | Computed |
| 24 | CIOMS: human oversight in proportion to risk; "human-in-the-loop" and "human-on-the-loop" | https://cioms.ch/wp-content/uploads/2026/03/WEB_2025_CIOMS_Artificial-intelligence_in_pharmacovigilance_report_EN.pdf | 200. Also doi:10.56759/cdob6397 |
| 24 | EMA and HMA guiding principles for language models: safe input of data, critical thinking and cross-checking of outputs, continuous learning, whom to consult | https://www.ema.europa.eu/en/documents/other/guiding-principles-use-large-language-models-regulatory-science-medicines-regulatory-activities_en.pdf | 200. First published September 2024, updated regularly |

## Part 4. Regulation, bias and privacy

| Slide | Claim or number | Source | Result |
|---|---|---|---|
| 26 | EMA and HMA adopted the AI workplan 2024 to 2028 in December 2023; four dimensions: guidance, policy and product support; AI tools and technology; collaboration and training; experimentation | https://www.ema.europa.eu/en/news/artificial-intelligence-workplan-guide-use-ai-medicines-regulation | 200. News of 18 Dec 2023. The page says the Management Board adopted it at its December meeting |
| 26 | Reflection paper on the use of AI in the medicinal product lifecycle, adopted by CHMP and CVMP in September 2024 | https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/artificial-intelligence/artificial-intelligence-guidance | 200. EMA/CHMP/CVMP/83833/2023 |
| 26 | Guiding principles on language models for network staff, September 2024 | Same page; PDF in slide 24 row | 200 |
| 26 | EMA and FDA published ten guiding principles for good AI practice in drug development on 14 January 2026 | https://www.ema.europa.eu/en/news/ema-fda-set-common-principles-ai-medicine-development-0 | 200. PDF https://www.ema.europa.eu/en/documents/other/guiding-principles-good-ai-practice-drug-development_en.pdf returns 200 |
| 26 | 2025 AI Observatory report published in June 2026 | https://www.ema.europa.eu/en/documents/report/2025-ai-observatory-report_en.pdf | 200. EMA/67888/2026 |
| 26 | Pharmacovigilance guidance will be a Q&A; stakeholder survey May 2026; public consultation on the draft planned for spring 2027 | https://www.ema.europa.eu/en/documents/other/summary-notes-hma-ema-group-focused-ai-industry-stakeholders_en.pdf | 200. HMA-EMA AI group with industry, 2 June 2026 |
| 26 | Network Data Steering Group workplan 2026 to 2028 (first published May 2025, updated February 2026) | https://www.ema.europa.eu/en/documents/other/network-data-steering-group-workplan-2026-2028-data-artificial-intelligence-medicines-regulation_en.pdf | 200 |
| 27 | FDA draft guidance, January 2025, docket FDA-2024-D-4689, "Draft Level 1 Guidance", "Not for implementation", comments due 7 April 2025; scope: nonclinical, clinical, postmarketing, manufacturing | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological | 200. Page still shows "Draft Guidance ... January 2025" on 2026-12-03 |
| 27 | Same guidance as PDF | https://www.fda.gov/media/184512/download | 200 |
| 27 | Context of use and credibility as defined in the guidance | Same page | The page text |
| 28 | CIOMS Working Group XIV: seven principles; report published 4 December 2025; 204 pages; ISBN 978-929036110-7; doi:10.56759/cdob6397; group established in early 2022 | https://cioms.ch/artificial-intelligence-inpv/ and https://cioms.ch/working_groups/working-group-xiv-artificial-intelligence-in-pharmacovigilance/ | 200 and 200. Crossref 200 for the DOI |
| 28 | ICH M15, Step 4 on 29 January 2026; AI and machine learning listed among model-informed methods | https://ich.org/harmonised-ich-m15-guideline-general-principles-model-informed-drug-development-adopted/ | 200. News of 9 Feb 2026 |
| 28 | No ICH guideline on AI in pharmacovigilance; the page named in the old list does not exist | https://ich.org/page/artificial-intelligence | 404 |
| 29 | AI Act: Regulation (EU) 2024/1689; in force 1 August 2024; applicable 2 August 2026; prohibited practices and AI literacy from 2 February 2025; general-purpose AI rules from 2 August 2025; transparency rules August 2026 | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai | 200 |
| 29 | AI Omnibus entered into force on 27 July 2026; Annex III high-risk rules from 2 December 2027; Annex I from 2 August 2028 | https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force and the page above | 200 and 200 |
| 29 | High-risk areas: biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, justice; AI safety components of products; pharmacovigilance is not listed | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai | 200. Annex III page https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3 returns 200; Annex I page returns 200 |
| 30 | A US health algorithm used health cost as a proxy for need; the bias "reduces the number of Black patients identified for extra care by more than half" | doi:10.1126/science.aax2342 | Crossref 200. Obermeyer et al., Science 366(6464):447-453, 2019. Quote from the abstract |
| 30 | A language model can return its training text verbatim | https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting | 200. Carlini et al., USENIX Security 2021 |
| 30 | EMA: safe input of data and cross-checking of outputs; CIOMS: data privacy principle | See slide 24 and slide 28 rows | 200 |
| 32 | Repository URL https://github.com/dspachos/ai-in-pharmacovigilance; the QR code encodes the same URL | Same URL | 200 on 2026-12-04. The QR code on the printed page decodes to the URL (checked with zxing-cpp) |

## Claims I dropped because I could not source them

These come from `ai-in-pharmacovigilance/README.md` or from my own drafts. None
of them is on a slide.

| Claim | Why dropped |
|---|---|
| F1 scores of 0.66 to 0.97 for adverse event extraction | Both cited DOIs return 404 (10.1007/s40264-024-01435-1, 10.1002/pds.5921) |
| AUC above 0.92 in signal detection | Cited DOIs return 404 |
| Near-perfect precision in duplicate detection over 30 million records | Cited DOI returns 404 |
| 60 to 100 percent accuracy in ICSR structuring | Cited DOI returns 404 |
| Signals detected 7 to 22 months earlier | Cited DOI returns 404 |
| 30.1 billion dollars of annual adverse drug reaction burden | Cited DOI returns 404 |
| 39 percent less processing time per ICSR | Cited DOIs return 404 |
| vigiMatch-ML, 8,000 duplicates a day, UMC Technical Report 2025-01 | URL gives no response; no such report found on the UMC site |
| AI triage of ICSRs at the Swedish Medical Products Agency, Pacurariu et al. 2025 | DOI 10.1007/s40264-025-01489-x returns 404; no other source found |
| Positive predictive values of 71.4 percent and 87.3 percent for causality assessment | Cited DOI returns 404 |
| The FDA draft guidance makes human oversight mandatory in ICSR processing | The guidance text on the FDA page has no such requirement |
| The EMA workplan mandates validation, transparency and continuous performance monitoring | The workplan is a plan of work in four dimensions. The EMA page does not use these words |
| The CIOMS report concluded a public consultation in June 2025 | The CIOMS site reports a consensus report published on 4 December 2025, with no consultation step |
| An ICH reflection paper on AI in pharmacovigilance | Does not exist. The URL returns 404 |
| Pharmacovigilance AI tools are high-risk under the EU AI Act | Pharmacovigilance is not on the high-risk list of the Commission's page |
| Deep learning for signal detection in VAERS, Botsis et al. 2024 | DOI returns 404 |
| Federated learning for pharmacovigilance, Arnau et al. 2025 | DOI returns 404 |
| Data quality and bias in pharmacovigilance AI, Moore et al. 2025 | DOI returns 404 |
| Schmider et al. 2025, Clinical Pharmacology & Therapeutics 107(1):123-134 | Wrong citation. The real paper is from 2019, volume 105(4), pages 954-961, doi:10.1002/cpt.1255 |
| Ventola 2024, Pharmacoepidemiology and Drug Safety | The DOI belongs to a paper on COVID-19 |
| A share of adverse drug reactions that is never reported | No primary source found. Not used |
| "Three of five URLs are dead" in the old list | My check found four of five dead. The slide says four |

## Two details of the old list

The old list gives the FDA URL correctly. Its EMA workplan URL has the right
document name and returns 404; the workplan lives behind the EMA news page of
18 December 2023. The CIOMS report exists, with another URL, another title
format and a publication date of 4 December 2025.

Re-checked on 2026-12-05 with Crossref and one request per identifier: same
result for all 13. The summary carries a notice at its top since that date,
with the counts of slide 7. A Word export of the same text is in `paper/`,
with the same 13 references and no notice.

## How to re-check

```sh
# every DOI in this file
grep -o 'doi:10\.[^ |]*' lecture/SOURCES.md | sort -u | sed 's/doi://' | while read d; do
  printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' https://api.crossref.org/works/$d)" "$d"; done

# every URL in this file
grep -o 'https://[^ )]*' lecture/SOURCES.md | sort -u | while read u; do
  printf '%s %s\n' "$(curl -s -o /dev/null -L --max-time 30 -A 'Mozilla/5.0' -w '%{http_code}' "$u")" "$u"; done
```

A DOI row passes when the Crossref title is the cited title. A URL row passes
with 200. The two URLs that are listed as dead on slide 7 are the exception and
must keep failing.
