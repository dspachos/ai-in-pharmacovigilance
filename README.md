# AI in Pharmacovigilance

> Transforming Drug Safety Monitoring through Artificial Intelligence

Pharmacovigilance (PV) is the science and activities related to detecting, assessing, understanding, and preventing adverse effects or any other drug-related problems. With exponential growth in safety data from electronic health records, social media, and global databases like FDA's FAERS and WHO's VigiBase, artificial intelligence has become essential for modern drug safety monitoring.

## 📖 Main Guide

### [Artificial Intelligence in Pharmacovigilance](./ai-in-pharmacovigilance/)

A comprehensive overview of AI applications in drug safety monitoring, with a checked source for every number. It covers:

- **Automated Case Processing**: NLP extracts adverse events from unstructured sources; a pilot with three vendors confirmed the feasibility (Schmider et al., 2019)
- **Signal Detection**: Quantitative methods find disproportionate reporting, and vigiRank ranked signals better than disproportionality alone (Caster et al., 2014, 2017)
- **Regulatory Framework**: The EMA reflection paper (2024), the FDA draft guidance (2025) and the CIOMS Working Group XIV report (2025)
- **Real-world Applications**: Duplicate detection in VigiBase with vigiMatch (Tregunno et al., 2014; Barrett et al., 2026)
- **Future Trends**: Large language models for extraction and database queries, under human oversight

---

## 📚 Foundational Knowledge

To fully understand AI applications in pharmacovigilance, review these core concepts:

### 1. [What is an LLM?](./what-is-an-llm/)
- Learn about Large Language Models, their architecture, and how they process language
- Topics covered: Transformer architecture, tokenization, embeddings, and text generation
- **Visual Guide**: [what-is-an-llm.png](./what-is-an-llm/what-is-an-llm.png)

### 2. [What is an AI Agent?](./what-is-an-agent/)
- Understanding AI agents: autonomous, goal-oriented, interactive, and adaptive systems
- The perception-reason-action-learning cycle
- **Visual Guide**: [what-is-an-agent.png](./what-is-an-agent/what-is-an-agent.png)

### 3. [AI Agents in Medicine](./ai-agents-in-medicine/)
- Key applications in healthcare:
  - **Diagnostic Support**: Analyzing medical images and patient data
  - **Drug Discovery & Development**: Accelerating pharmaceutical research
  - **Patient Monitoring & Prediction**: Real-time health data analysis
  - **Virtual Health Assistants**: 24/7 patient support systems
- **Visual Guide**: [ai-agents-in-medicine.png](./ai-agents-in-medicine/ai-agents-in-medicine.png)

### 4. [How LLMs Work](./how-llms-work/)
- Learn the core mechanics of Large Language Models: training, tokenization, transformer architecture, output prediction, and fine-tuning.
- Topics covered: Autocomplete on steroids, statistical structure of language, attention mechanism, RLHF.
- **Visual Guide**: [how-llms-work.png](./how-llms-work/how-llms-work.png)

---

## 🤖 Practical Implementation

### [AI Agent for Healthcare Content Analysis](./agent/)

A practical implementation demonstrating AI applications in pharmacovigilance. This agent analyzes healthcare content from web sources to extract demographic information, medications, and adverse events using advanced AI techniques.

**Applications**:
- Pharmacovigilance monitoring of patient discussions
- Content analysis for drug safety surveillance
- Automated extraction from healthcare forums
- Real-time adverse event detection from web sources

**Architecture Diagram**:
![AI Agent for Healthcare Content Analysis](./agent/diagram.png)

**Resources**:
- 🐍 [Source Code](./agent/)

---

## 🎯 Study Path

### For Beginners
1. Start with **[What is an LLM?](./what-is-an-llm/)** - Understand the fundamentals of Large Language Models
2. Review **[What is an AI Agent?](./what-is-an-agent/)** - Learn about autonomous AI systems
3. Review **[How LLMs Work](./how-llms-work/)** - Learn the core mechanics of LLMs
4. Read **[AI in Pharmacovigilance](./ai-in-pharmacovigilance/)** - An overview of the field with checked references

### For Healthcare Professionals
1. **[AI Agents in Medicine](./ai-agents-in-medicine/)** - Broader healthcare context
2. **[How LLMs Work](./how-llms-work/)** - Learn the core mechanics of LLMs
3. **[AI in Pharmacovigilance](./ai-in-pharmacovigilance/)** - Specific applications to drug safety
4. **[Methods and evidence](./ai-in-pharmacovigilance/)** - A source for each performance number

### For Technical Implementers
1. **[What is an LLM?](./what-is-an-llm/)** - Technical foundations
2. **[What is an AI Agent?](./what-is-an-agent/)** - Agent architectures
3. **[How LLMs Work](./how-llms-work/)** - Learn the core mechanics of LLMs
4. **[AI in Pharmacovigilance](./ai-in-pharmacovigilance/)** - Implementation considerations
5. **[AI Agent for Healthcare Content Analysis](./agent/)** - Practical implementation
6. **[Case studies and regulations](./ai-in-pharmacovigilance/)** - Duplicate detection, signal ranking, and the EMA and FDA texts

---

## 🔑 Key evidence

Each fact has its full reference in [the summary](./ai-in-pharmacovigilance/#references).

- **44.3 million** reports in VigiBase at the end of 2025 (UMC Annual Report 2025)
- **21.1 million** reports in FAERS (openFDA, release of October 2026)
- **94%** median under-reporting of adverse drug reactions, across 37 studies (Hazell and Shakir, 2006)
- **6.5%** of 18,820 hospital admissions were related to an adverse drug reaction (Pirmohamed et al., 2004)
- **3.1% versus 1.2%** of initial assessments became signals with vigiRank and with disproportionality alone (Caster et al., 2017)
- **55% and 18%** of the ChatGPT-3.5 and GPT-4 references were fabricated in one study (Walters and Wilder, 2023)

---

## Quick Reference

| Component | Purpose | Key Takeaway |
|-----------|---------|--------------|
| **LLMs** | Process and extract information from unstructured text | Enable automated adverse event detection |
| **AI Agents** | Autonomous decision-making and action | Create proactive safety monitoring systems |
| **NLP** | Extract entities from medical text | Find adverse events in notes and posts, with F-scores around 0.8 |
| **Machine Learning** | Pattern recognition in large datasets | Rank drug-event pairs for review (vigiRank) |
| **Predictive Analytics** | Forecast emerging risks | Shift from reactive to preventive PV |

---

*This repository serves as a comprehensive reference for understanding and implementing AI in pharmacovigilance, from foundational concepts to practical applications.*

---

*Images in this repository are AI generated.*
