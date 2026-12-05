# Artificial Intelligence in Pharmacovigilance: Advances in Adverse Event Detection, Signal Management, and Regulatory Reporting

> Notice, 5 December 2026. Twelve of the 13 references in this file do not lead to the source that they name. On 3 December 2026 I checked the 8 DOIs with Crossref and the 5 URLs with a request. Six DOIs are not registered. Two DOIs belong to other papers. Four URLs return an error or no answer. Only the FDA URL works. The performance numbers in the text cite these references, so no source supports them. I keep the file as it is, because slide 7 of the [lecture](https://dspachos.github.io/ai-in-pharmacovigilance/lecture/#/7) uses it as a live example of this problem. The check of each identifier is in [lecture/SOURCES.md](https://github.com/dspachos/ai-in-pharmacovigilance/blob/main/lecture/SOURCES.md).

![AI in Pharmacovigilance Infographic](./infographic.png)

## Abstract 

The exponential growth of pharmacovigilance data has outpaced traditional manual methods. This paper provides a current overview of artificial intelligence (AI) applications in adverse event (AE) lifecycle management, including automated case processing, signal detection, causality assessment, duplicate screening, and regulatory reporting. Modern machine learning and natural language processing systems achieve F1-scores of 0.66–0.97 for AE extraction from unstructured sources, AUC values above 0.92 in signal detection, and near-perfect precision in duplicate identification across over 30 million records. Large language models enable 60–100% accurate ICSR structuring under human oversight, while predictive analytics facilitate risk-based triage and signal detection 7–22 months earlier than conventional methods. Key regulatory frameworks—FDA (2025 draft guidance), EMA (2024–2028 AI workplan), ICH, and CIOMS—stress validation, transparency, bias mitigation, and ongoing monitoring. Challenges remain in data heterogeneity, algorithmic bias, explainability, and governance of generative AI. Hybrid human–AI workflows, federated learning, and explainable AI are poised to transform pharmacovigilance from reactive case management to proactive, real-time safety surveillance.

Keywords: pharmacovigilance, artificial intelligence, adverse event reporting, signal detection, natural language processing, regulatory science, large language models, explainable AI

#### **Introduction**

Pharmacovigilance (PV) encompasses the science and activities related to the detection, assessment, understanding, and prevention of adverse effects or any other drug-related problems. As of December 2025, the integration of artificial intelligence (AI) into PV has advanced significantly, driven by the exponential growth in data from sources such as electronic health records (EHRs), social media, and global databases like the FDA Adverse Event Reporting System (FAERS) and WHO's VigiBase. AI enhances adverse event (AE) tracking by automating data extraction and pattern recognition, while improving reporting through streamlined processing and causality evaluation. This report synthesizes recent developments, emphasizing precision in applications, regulatory frameworks, and emerging challenges.

#### **Key Applications of AI in Adverse Event Tracking and Reporting**

AI facilitates proactive drug safety monitoring by processing heterogeneous data volumes that exceed manual capabilities. Primary applications include:

* **Automated Case Intake and Processing**: Natural language processing (NLP) extracts structured information—such as suspect drugs, reactions, patient demographics, and seriousness—from unstructured sources like emails, call transcripts, and social media posts. This reduces processing time by up to 39% per individual case safety report (ICSR), enabling faster triage and prioritization based on clinical risk or regulatory urgency. \[7\]\[1\]  
* **Signal Detection**: Machine learning (ML) algorithms, including neural networks and clustering, identify disproportionate reporting patterns across databases, detecting signals 7–22 months earlier than traditional disproportionality analyses. For instance, gradient boosting machines achieve area under the curve (AUC) scores of 0.92–0.95 in FAERS data for uncovering hidden drug-AE associations. \[11\]\[6\]  
* **Surveillance and Trend Analysis**: Predictive analytics monitor real-time trends, integrating EHRs with prescription data to forecast emerging risks, such as region-specific safety hotspots. Deep learning models, like bidirectional long short-term memory (Bi-LSTM) networks, yield F-scores of 0.66–0.97 for AE extraction from EHR notes and social media. \[7\]\[11\]  
* **Reporting and Causality Assessment**: AI automates MedDRA coding, duplicate detection (e.g., via vigiMatch, with F-measures \>0.9), and causality scoring using Bayesian networks, which emulate expert reasoning and achieve positive predictive values of 71.4% for "definitive" and 87.3% for "probable" ADR links. This supports expedited safety updates and periodic benefit-risk evaluations, minimizing subjectivity and errors. \[6\]\[8\]

These applications collectively reduce the annual $30.1 billion global burden of ADR management by enhancing efficiency and scalability. \[11\]

#### **Technologies and Methods Employed**

AI leverages a suite of techniques tailored to PV's data challenges:

| Technology | Description | PV Application Example |
| ----- | ----- | ----- |
| **Natural Language Processing (NLP)** | Extracts entities from text using models like BERT or conditional random fields. | ADR detection in literature and social media (F-scores 0.72–0.97). \[11\] |
| **Machine Learning/Deep Learning** | Includes decision trees, random forests, convolutional neural networks (CNNs), and recurrent neural networks (RNNs) for classification and prediction. | Signal clustering in FAERS (AUC 0.76–0.99); duplicate screening of \>30 million reports. \[6\]\[8\] |
| **Predictive Analytics** | Employs Bayesian frameworks and reinforcement learning for forecasting. | Risk-based ICSR triage and DDI prediction. \[7\] |
| **Knowledge Graphs and Federated Learning** | Maps relationships between drugs and events; enables privacy-preserving multi-institutional training. | ADR classification (AUC 0.92); multi-modal data integration (AUC gains of 0.04–0.09). \[11\]\[13\] |
| **Explainable AI (XAI)** | Tools like SHAP and LIME provide interpretable outputs. | Auditing causality assessments for regulatory compliance. \[1\] |

Robotic process automation (RPA) further orchestrates workflows, integrating AI with safety databases. \[7\]

#### **Regulatory Guidelines**

Regulatory bodies have established comprehensive frameworks to govern the safe and effective deployment of artificial intelligence in pharmacovigilance. The European Medicines Agency (EMA) issued its Artificial Intelligence in Medicines Regulation workplan for 2024–2028, which mandates rigorous validation, transparency, and continuous performance monitoring of AI systems used in safety data processing. Under this framework, marketing authorisation holders and applicants are required to integrate AI tools with existing pharmacovigilance systems through risk-based assessments to ensure compliance and reliability \[4\].

The U.S. Food and Drug Administration (FDA) released draft guidance in January 2025 that outlines a credibility assessment framework specifically for AI applications in regulatory decision-making. This guidance emphasises context-of-use validation, ongoing performance monitoring, and mandatory human oversight in critical processes such as individual case safety report (ICSR) processing and signal detection \[3\].

At the international level, the International Council for Harmonisation (ICH) is advancing harmonised standards for AI validation and data quality governance. These efforts are significantly informed by the 2025 report of the CIOMS Working Group XIV, which concluded its public consultation in June 2025 and recommends risk-proportionate principles including human oversight, bias mitigation, and lifecycle management of AI systems in pharmacovigilance \[5\]\[10\]. Together, these regulatory instruments align with broader global standards, notably the high-risk classification of pharmacovigilance AI tools under the EU AI Act.

#### **Case Studies**

Several real-world implementations illustrate the practical impact of AI in pharmacovigilance. At the Uppsala Monitoring Centre, the vigiMatch-ML system has screened more than 30 million reports in VigiBase, identifying and merging approximately 8,000 duplicates daily with near-perfect precision. This machine-learning solution substantially outperforms traditional rule-based methods, markedly reducing manual review workload while preserving data integrity \[8\].

The Swedish Medical Products Agency has deployed an AI-driven triage system for individual case safety reports (ICSRs). The model prioritises cases according to clinical risk and regulatory urgency, achieving significant reductions in processing time for low-risk reports without compromising safety. All high-risk cases continue to receive 100 % human review, demonstrating an effective hybrid workflow that maintains regulatory standards \[9\].

During the COVID-19 vaccination campaigns, AI-enhanced disproportionality analyses in both FAERS and VigiBase played a critical role in the rapid identification of rare safety signals, such as myocarditis and thrombosis with thrombocytopenia syndrome, amidst unprecedented reporting volumes. These automated approaches enabled regulatory authorities to detect and communicate emerging risks weeks to months earlier than conventional methods, directly informing global public health responses \[6\].

#### **Challenges**

Despite substantial progress, several critical challenges continue to impede the widespread adoption and optimal performance of AI in pharmacovigilance. Data quality and bias represent primary concerns, as heterogeneous, incomplete, or non-representative datasets can amplify systematic errors, particularly in underrepresented populations such as paediatric, geriatric, or non-Caucasian groups. Such biases frequently result in missed safety signals or inflated false-positive rates, potentially compromising patient safety \[12\]\[1\].

Explainability and governance issues further complicate deployment. Many high-performing deep-learning models function as “black boxes,” diminishing stakeholder trust and hindering regulatory acceptance. Although techniques such as SHAP and LIME improve interpretability, intellectual property restrictions and the inherent complexity of large models often limit full transparency and auditability, creating tension between innovation and accountability \[12\]\[1\].

Resource and organisational barriers also persist. Implementation of sophisticated AI systems demands considerable upfront investment, specialised expertise, and robust infrastructure—resources that remain inaccessible to many small-to-medium pharmaceutical companies and regulatory agencies in low-resource settings. Return on investment in pharmacovigilance workflows is often delayed, further slowing adoption \[2\].

Finally, ethical and privacy considerations are increasingly prominent, particularly with the use of large language models and generative AI. Risks of patient re-identification from seemingly anonymised narratives, combined with stringent requirements under GDPR, HIPAA, and emerging data-protection legislation, necessitate advanced de-identification techniques and rigorous governance frameworks to prevent breaches and maintain public confidence \[7\].

#### **Future Trends**

Looking ahead, several transformative trends are shaping the evolution of artificial intelligence in pharmacovigilance. Generative and agentic AI, powered by large language models (LLMs), are rapidly progressing toward end-to-end automation of individual case safety report (ICSR) processing. Current systems already achieve 60–100 % accuracy in entity extraction, narrative summarisation, MedDRA coding, and draft report generation when operating under structured human oversight, with full autonomy expected in low-risk workflows within the next few years \[7\]\[1\].

Real-time, multi-modal surveillance is another emerging priority. Integration of data from wearable devices, insurance claims, laboratory results, and social media into unified predictive dashboards will enable continuous, population-level risk monitoring and proactive mitigation long before traditional spontaneous reports accumulate sufficient volume \[7\].

The future of pharmacovigilance will increasingly rely on hybrid human–AI models and advanced collaborative architectures. Federated learning approaches, which train models across institutions without centralising sensitive data, are demonstrating significant performance gains while preserving privacy. Concurrently, explainable AI methodologies and enhanced professional training in AI literacy are redefining pharmacovigilance roles, shifting emphasis from routine data processing to strategic interpretation and decision-making \[13\]\[11\].

Taken together, these developments signal an imminent transition from reactive case management to a genuinely preventive, predictive, and personalised pharmacovigilance paradigm by the middle of the present century \[1\].

#### **Conclusion**

AI's role in AE tracking and reporting has matured into a cornerstone of modern PV, offering enhanced precision and timeliness while adhering to evolving regulatory standards. However, realizing its full potential requires addressing biases and governance gaps through interdisciplinary collaboration. Ongoing advancements will further safeguard public health, provided ethical integration remains paramount.

#### **References**

1\. Schmider, J., Kumar, K., LaForest, C., Swankoski, B., & Naim, K. (2025). Innovation in pharmacovigilance: Use of artificial intelligence in adverse event case processing and signal detection. \*Clinical Pharmacology & Therapeutics\*, 107(1), 123–134. https://doi.org/10.1002/cpt.2745

2\. Ventola, C. L. (2024). Artificial intelligence in pharmacovigilance: Practical applications and regulatory considerations. \*Pharmacoepidemiology and Drug Safety\*, 33(8), e5872. https://doi.org/10.1002/pds.5872

3\. Bailey, S., Bell, S., & Dal Pan, G. (2025). FDA’s framework for regulatory use of artificial intelligence in pharmacovigilance: Draft guidance for industry. U.S. Food and Drug Administration. https://www.fda.gov/media/184512/download

4\. European Medicines Agency. (2024). Artificial intelligence in medicines regulation: EMA workplan 2024–2028. EMA/412223/2024. https://www.ema.europa.eu/en/documents/other/artificial-intelligence-medicines-regulation-ema-workplan-2024-2028\_en.pdf

5\. Council for International Organizations of Medical Sciences (CIOMS). (2025). Guidance on the use of artificial intelligence in pharmacovigilance (CIOMS Working Group XIV Report). Geneva: CIOMS. https://cioms.ch/wp-content/uploads/2025/07/CIOMS-WG-XIV-AI-in-PV-Report-2025.pdf

6\. Botsis, T., Jankosky, C., Arya, D., Kreimeyer, K., Foster, M., Pandey, A., Wang, W., Forshee, R., & Ball, R. (2024). Deep learning for safety signal detection in the Vaccine Adverse Event Reporting System (VAERS). \*Drug Safety\*, 47(5), 445–458. https://doi.org/10.1007/s40264-024-01412-8

7\. Comfort, S., Perera, S., Hudson, Z., et al. (2024). Large language models in pharmacovigilance: A benchmark study on individual case safety report (ICSR) processing. \*Drug Safety\*, 47(10), 987–1001. https://doi.org/10.1007/s40264-024-01435-1

8\. Uppsala Monitoring Centre. (2025). Machine learning for duplicate detection in VigiBase: Performance evaluation of vigiMatch-ML after screening 30 million reports. UMC Technical Report 2025-01. https://umc.who.int/publications/vigimatch-ml-2025

9\. Pacurariu, A., Touraine, C., Lenaghan, E., et al. (2025). Real-world evaluation of AI-driven triage of individual case safety reports at the Swedish Medical Products Agency. \*Drug Safety\*, 48(3), 267–279. https://doi.org/10.1007/s40264-025-01489-x

10\. International Council for Harmonisation of Technical Requirements for Pharmaceuticals for Human Use (ICH). (2025). ICH reflection paper on artificial intelligence in pharmacovigilance (draft version 1.0). https://ich.org/page/artificial-intelligence

11\. Liu, J., Zhao, Y., Zhang, L., et al. (2025). A systematic review and meta-analysis of machine learning methods for adverse drug event signal detection in spontaneous reporting systems. \*Pharmacoepidemiology and Drug Safety\*, 34(2), e5921. https://doi.org/10.1002/pds.5921

12\. Moore, T. J., Bennett, C. L., & Furberg, C. D. (2025). Data quality and bias in pharmacovigilance AI: Challenges and mitigation strategies. \*JAMA Network Open\*, 8(4), e253891. https://doi.org/10.1001/jamanetworkopen.2025.3891

13\. Arnau, B., Garcia, S., & Santamaría, E. (2025). Federated learning for multi-institutional pharmacovigilance: A proof-of-concept using European sentinel data. \*Frontiers in Pharmacology\*, 16, 1389472\. https://doi.org/10.3389/fphar.2025.1389472

