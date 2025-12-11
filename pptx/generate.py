from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_presentation():
    # Initialize Presentation
    prs = Presentation()

    # --- THEME SETTINGS ---
    # We define a simple "Corporate Blue" theme strategy
    PRIMARY_COLOR = RGBColor(0, 51, 102)  # Dark Blue
    SECONDARY_COLOR = RGBColor(100, 100, 100)  # Grey
    ACCENT_COLOR = RGBColor(0, 102, 204)  # Lighter Blue

    def apply_title_style(shape):
        """Applies theme to titles."""
        if not shape.text_frame:
            return
        p = shape.text_frame.paragraphs[0]
        p.font.color.rgb = PRIMARY_COLOR
        p.font.bold = True
        p.font.name = 'Arial'

    def apply_body_style(shape):
        """Applies theme to body text."""
        if not shape.text_frame:
            return
        for paragraph in shape.text_frame.paragraphs:
            paragraph.font.name = 'Arial'
            paragraph.font.size = Pt(18)
            paragraph.font.color.rgb = RGBColor(50, 50, 50)

    # --- SLIDE DATA ---
    # Structure: (Layout_Index, Title, [Content List])
    # Layout 0 = Title Slide, Layout 1 = Content Slide
    slides_data = [
        (0, "Artificial Intelligence in Pharmacovigilance",
         ["Advances in Adverse Event Detection, Signal Management, and Regulatory Reporting",
          "Based on Current Trends and Regulatory Frameworks (2024–2025)"]),

        (1, "The State of Pharmacovigilance (PV)",
         ["Definition: PV involves the detection, assessment, and prevention of adverse effects.",
          "The Driver: Manual methods cannot keep pace with exponential data growth (EHRs, FAERS, VigiBase).",
          "Current Status: As of Dec 2025, AI integration has advanced significantly in tracking and reporting."]),

        (1, "Key Applications Overview",
         ["AI facilitates proactive monitoring through four primary applications:",
          "1. Automated Case Intake and Processing",
          "2. Signal Detection",
          "3. Surveillance and Trend Analysis",
          "4. Reporting and Causality Assessment"]),

        (1, "Automated Case Intake (NLP)",
         ["Function: Extracts structured info (drugs, reactions) from unstructured sources (emails, social media).",
          "Performance: Reduces processing time by up to 39% per ICSR.",
          "Enables faster triage based on clinical risk or regulatory urgency.",
          "Accuracy: F1-scores of 0.66–0.97 for extraction."]),

        (1, "Signal Detection",
         ["Capability: ML algorithms identify disproportionate reporting patterns.",
          "Impact: Detects signals 7–22 months earlier than traditional analyses.",
          "Accuracy: Gradient boosting machines achieve AUC 0.92–0.95 in FAERS data."]),

        (1, "Surveillance and Trend Analysis",
         ["Real-time Monitoring: Integrates EHRs with prescription data to forecast risks.",
          "Deep Learning: Bi-LSTM networks extract AEs from EHR notes and social media.",
          "Performance: F-scores of 0.66–0.97 for extraction."]),

        (1, "Reporting and Causality Assessment",
         ["MedDRA Coding: AI automates coding and duplicate detection.",
          "Duplicate Detection: vigiMatch achieves F-measures >0.9.",
          "Causality Scoring: Bayesian networks emulate expert reasoning (PPV 71.4%-87.3%).",
          "Economic Impact: Reduces the annual $30.1 billion burden of ADR management."]),

        (1, "Technologies Tailored to PV",
         ["NLP (e.g., BERT): ADR detection in literature/social media.",
          "ML/Deep Learning (CNNs, RNNs): Signal clustering and duplicate screening.",
          "Predictive Analytics: Risk-based ICSR triage and DDI prediction.",
          "Knowledge Graphs: Mapping relationships between drugs and events.",
          "Explainable AI (XAI): Auditing causality assessments for compliance."]),

        (1, "Regulatory Landscape (USA & EU)",
         ["FDA (USA): Jan 2025 draft guidance focuses on credibility assessment and human oversight.",
          "EMA (Europe): 2024–2028 AI workplan mandates validation, transparency, and monitoring.",
          "Req: Marketing authorisation holders must integrate AI via risk-based assessments."]),

        (1, "Global Regulatory Standards",
         ["ICH: Advancing harmonised standards for validation and governance.",
          "CIOMS: 2025 report recommends human oversight, bias mitigation, and lifecycle management.",
          "EU AI Act: Classifies PV AI tools as high-risk, requiring strict adherence."]),

        (1, "Case Study: Uppsala Monitoring Centre",
         ["System: vigiMatch-ML system deployed in VigiBase.",
          "Scale: Screened over 30 million reports.",
          "Result: Merges ~8,000 duplicates daily with near-perfect precision.",
          "Benefit: Outperforms rule-based methods, reducing manual workload."]),

        (1, "Case Study: Swedish Medical Products Agency",
         ["System: AI-driven triage for ICSRs.",
          "Method: Prioritizes cases by clinical risk and regulatory urgency.",
          "Outcome: Reduced processing time for low-risk reports.",
          "Safety Net: High-risk cases receive 100% human review (Hybrid Workflow)."]),

        (1, "Case Study: COVID-19 Response",
         ["Context: Unprecedented reporting volumes during vaccination.",
          "Action: AI-enhanced disproportionality analyses in FAERS and VigiBase.",
          "Result: Rapid ID of rare signals (myocarditis, thrombosis).",
          "Timing: Weeks to months earlier than conventional methods."]),

        (1, "Challenges: Data Quality & Bias",
         ["Heterogeneity: Datasets are often incomplete or non-representative.",
          "Bias: Errors amplified in underrepresented populations (paediatric, geriatric).",
          "Consequence: Missed safety signals or inflated false-positive rates."]),

        (1, "Challenges: Trust & Resources",
         ["'Black Box' Issue: Lack of explainability hinders regulatory acceptance.",
          "Resources: Sophisticated AI requires investment and expertise often inaccessible to smaller entities.",
          "ROI: Return on investment is often delayed, slowing adoption."]),

        (1, "Challenges: Ethics & Privacy",
         ["Re-identification: Risks exist even in anonymised narratives.",
          "Compliance: Must adhere to GDPR, HIPAA, and emerging laws.",
          "Requirement: Advanced de-identification and rigorous governance needed."]),

        (1, "Future Trends: Generative AI",
         ["Automation: Generative AI & LLMs moving toward end-to-end ICSR processing.",
          "Capabilities: 60–100% accuracy in extraction and summarisation under oversight.",
          "Prediction: Full autonomy in low-risk workflows expected soon."]),

        (1, "Future Trends: Surveillance Models",
         ["Multi-modal: Integration of wearables, claims, and labs for population monitoring.",
          "Federated Learning: Training across institutions without centralising sensitive data.",
          "Workforce: Shift from routine processing to strategic interpretation."]),

        (1, "Conclusion",
         ["Summary: AI is now a cornerstone of PV, offering precision and timeliness.",
          "Transformation: Moving from reactive to proactive, predictive pharmacovigilance.",
          "Requirement: Success requires addressing bias and ensuring ethical integration."])
    ]

    # --- GENERATE SLIDES ---
    for layout_idx, title_text, content_items in slides_data:
        # Create Slide
        # Layout 0 is typically 'Title Slide', Layout 1 is 'Title and Content'
        if layout_idx >= len(prs.slide_layouts):
            layout_idx = 1 # Fallback

        slide_layout = prs.slide_layouts[layout_idx]
        slide = prs.slides.add_slide(slide_layout)

        # Set Title
        if slide.shapes.title:
            title = slide.shapes.title
            title.text = title_text
            apply_title_style(title)

        # Set Content
        if layout_idx == 0:  # Title Slide
            # Usually placeholder[1] is the subtitle on a standard Title Slide
            if len(slide.placeholders) > 1:
                subtitle = slide.placeholders[1]
                subtitle.text = "\n".join(content_items)
                if subtitle.text_frame:
                    for p in subtitle.text_frame.paragraphs:
                        p.font.color.rgb = ACCENT_COLOR
                        p.font.size = Pt(24)

        else:  # Content Slide
            # Usually placeholder[1] is the body content
            if len(slide.placeholders) > 1:
                body_shape = slide.placeholders[1]
                if body_shape.has_text_frame:
                    tf = body_shape.text_frame
                    tf.clear()  # Clear default empty paragraph

                    for item in content_items:
                        p = tf.add_paragraph()
                        p.text = item
                        p.level = 0

                        # Check if item looks like a sub-point
                        if item.strip().startswith(("1.", "2.", "3.", "4.")):
                             p.level = 1

                    apply_body_style(body_shape)

    # Save
    file_name = "AI_in_Pharmacovigilance.pptx"
    prs.save(file_name)
    print(f"Presentation saved successfully as {file_name}")

if __name__ == "__main__":
    create_presentation()
