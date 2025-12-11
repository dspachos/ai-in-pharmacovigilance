from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    # Initialize Presentation
    prs = Presentation()

    # --- THEME COLORS ---
    DARK_BLUE = RGBColor(0, 32, 96)      # Deep Navy
    LIGHT_BLUE = RGBColor(0, 112, 192)   # Bright Accent
    WHITE = RGBColor(255, 255, 255)
    TEXT_GREY = RGBColor(64, 64, 64)

    def style_title_slide(slide):
        """Creates a dark blue cover slide."""
        # 1. Create a full-slide background rectangle
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            0, 0, prs.slide_width, prs.slide_height
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = DARK_BLUE
        bg.line.fill.background() # No border

        # 2. Add Title Text on top
        title_box = slide.shapes.add_textbox(
            Inches(1), Inches(2.5), Inches(8), Inches(2)
        )
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.add_paragraph()
        p.text = "Artificial Intelligence in Pharmacovigilance"
        p.font.name = "Arial"
        p.font.size = Pt(44)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

        # 3. Add Subtitle Text
        sub_box = slide.shapes.add_textbox(
            Inches(1), Inches(4.5), Inches(8), Inches(2)
        )
        tf_sub = sub_box.text_frame
        tf_sub.word_wrap = True
        p_sub = tf_sub.add_paragraph()
        p_sub.text = "Advances in Adverse Event Detection, Signal Management, and Regulatory Reporting\n\nBased on Current Trends and Regulatory Frameworks (2024–2025)"
        p_sub.font.name = "Arial"
        p_sub.font.size = Pt(20)
        p_sub.font.color.rgb = LIGHT_BLUE
        p_sub.alignment = PP_ALIGN.CENTER

    def style_content_slide(slide, title_text):
        """Applies a header bar design to content slides."""
        # 1. Add Header Bar
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            0, 0, prs.slide_width, Inches(1.2)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = DARK_BLUE
        header.line.fill.background()

        # 2. Add Custom Title Text on top of Header
        title_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(0.2), Inches(9), Inches(1)
        )
        p = title_box.text_frame.paragraphs[0]
        p.text = title_text
        p.font.name = "Arial"
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.LEFT

        # 3. Add Footer Line
        footer = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            0, prs.slide_height - Inches(0.2), prs.slide_width, Inches(0.2)
        )
        footer.fill.solid()
        footer.fill.fore_color.rgb = LIGHT_BLUE
        footer.line.fill.background()

    def format_body_text(shape):
        """Styles the bullet points."""
        if not shape.has_text_frame:
            return
        for p in shape.text_frame.paragraphs:
            p.font.name = "Arial"
            p.font.size = Pt(18)
            p.font.color.rgb = TEXT_GREY
            p.space_after = Pt(10)

    # --- SLIDE DATA ---
    # Corrected structure: Always (Title, [Content List])
    slides_data = [
        ("TITLE", []), # FIXED: Removed the 3rd element that caused the crash

        ("The State of Pharmacovigilance (PV)",
         ["Definition: PV involves the detection, assessment, and prevention of adverse effects.",
          "The Driver: Manual methods cannot keep pace with exponential data growth (EHRs, FAERS, VigiBase).",
          "Current Status: As of Dec 2025, AI integration has advanced significantly in tracking and reporting."]),

        ("Key Applications Overview",
         ["AI facilitates proactive monitoring through four primary applications:",
          "1. Automated Case Intake and Processing",
          "2. Signal Detection",
          "3. Surveillance and Trend Analysis",
          "4. Reporting and Causality Assessment"]),

        ("Automated Case Intake (NLP)",
         ["Function: Extracts structured info (drugs, reactions) from unstructured sources (emails, social media).",
          "Performance: Reduces processing time by up to 39% per ICSR.",
          "Enables faster triage based on clinical risk or regulatory urgency.",
          "Accuracy: F1-scores of 0.66–0.97 for extraction."]),

        ("Signal Detection",
         ["Capability: ML algorithms identify disproportionate reporting patterns.",
          "Impact: Detects signals 7–22 months earlier than traditional analyses.",
          "Accuracy: Gradient boosting machines achieve AUC 0.92–0.95 in FAERS data."]),

        ("Surveillance and Trend Analysis",
         ["Real-time Monitoring: Integrates EHRs with prescription data to forecast risks.",
          "Deep Learning: Bi-LSTM networks extract AEs from EHR notes and social media.",
          "Performance: F-scores of 0.66–0.97 for extraction."]),

        ("Reporting and Causality Assessment",
         ["MedDRA Coding: AI automates coding and duplicate detection.",
          "Duplicate Detection: vigiMatch achieves F-measures >0.9.",
          "Causality Scoring: Bayesian networks emulate expert reasoning (PPV 71.4%-87.3%).",
          "Economic Impact: Reduces the annual $30.1 billion burden of ADR management."]),

        ("Technologies Tailored to PV",
         ["NLP (e.g., BERT): ADR detection in literature/social media.",
          "ML/Deep Learning (CNNs, RNNs): Signal clustering and duplicate screening.",
          "Predictive Analytics: Risk-based ICSR triage and DDI prediction.",
          "Knowledge Graphs: Mapping relationships between drugs and events.",
          "Explainable AI (XAI): Auditing causality assessments for compliance."]),

        ("Regulatory Landscape (USA & EU)",
         ["FDA (USA): Jan 2025 draft guidance focuses on credibility assessment and human oversight.",
          "EMA (Europe): 2024–2028 AI workplan mandates validation, transparency, and monitoring.",
          "Req: Marketing authorisation holders must integrate AI via risk-based assessments."]),

        ("Global Regulatory Standards",
         ["ICH: Advancing harmonised standards for validation and governance.",
          "CIOMS: 2025 report recommends human oversight, bias mitigation, and lifecycle management.",
          "EU AI Act: Classifies PV AI tools as high-risk, requiring strict adherence."]),

        ("Case Study: Uppsala Monitoring Centre",
         ["System: vigiMatch-ML system deployed in VigiBase.",
          "Scale: Screened over 30 million reports.",
          "Result: Merges ~8,000 duplicates daily with near-perfect precision.",
          "Benefit: Outperforms rule-based methods, reducing manual workload."]),

        ("Case Study: Swedish Medical Products Agency",
         ["System: AI-driven triage for ICSRs.",
          "Method: Prioritizes cases by clinical risk and regulatory urgency.",
          "Outcome: Reduced processing time for low-risk reports.",
          "Safety Net: High-risk cases receive 100% human review (Hybrid Workflow)."]),

        ("Case Study: COVID-19 Response",
         ["Context: Unprecedented reporting volumes during vaccination.",
          "Action: AI-enhanced disproportionality analyses in FAERS and VigiBase.",
          "Result: Rapid ID of rare signals (myocarditis, thrombosis).",
          "Timing: Weeks to months earlier than conventional methods."]),

        ("Challenges: Data Quality & Bias",
         ["Heterogeneity: Datasets are often incomplete or non-representative.",
          "Bias: Errors amplified in underrepresented populations (paediatric, geriatric).",
          "Consequence: Missed safety signals or inflated false-positive rates."]),

        ("Challenges: Trust & Resources",
         ["'Black Box' Issue: Lack of explainability hinders regulatory acceptance.",
          "Resources: Sophisticated AI requires investment and expertise often inaccessible to smaller entities.",
          "ROI: Return on investment is often delayed, slowing adoption."]),

        ("Challenges: Ethics & Privacy",
         ["Re-identification: Risks exist even in anonymised narratives.",
          "Compliance: Must adhere to GDPR, HIPAA, and emerging laws.",
          "Requirement: Advanced de-identification and rigorous governance needed."]),

        ("Future Trends: Generative AI",
         ["Automation: Generative AI & LLMs moving toward end-to-end ICSR processing.",
          "Capabilities: 60–100% accuracy in extraction and summarisation under oversight.",
          "Prediction: Full autonomy in low-risk workflows expected soon."]),

        ("Future Trends: Surveillance Models",
         ["Multi-modal: Integration of wearables, claims, and labs for population monitoring.",
          "Federated Learning: Training across institutions without centralising sensitive data.",
          "Workforce: Shift from routine processing to strategic interpretation."]),

        ("Conclusion",
         ["Summary: AI is now a cornerstone of PV, offering precision and timeliness.",
          "Transformation: Moving from reactive to proactive, predictive pharmacovigilance.",
          "Requirement: Success requires addressing bias and ensuring ethical integration."])
    ]

    # --- GENERATE SLIDES ---
    for index, (title_text, content_items) in enumerate(slides_data):

        if index == 0:  # Special Title Slide
            # Use blank layout (6) so we can draw our own background without fighting placeholders
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            style_title_slide(slide)

        else:  # Content Slides
            # Use 'Title Only' layout (5) to avoid default title placement issues,
            # we will draw our own title on the header bar.
            slide = prs.slides.add_slide(prs.slide_layouts[5])

            # Apply our Custom "Theme"
            style_content_slide(slide, title_text)

            # Add Body Text
            # We manually place the text box to ensure it sits nicely under the header
            body_box = slide.shapes.add_textbox(
                Inches(0.5), Inches(1.5), Inches(9), Inches(5)
            )
            tf = body_box.text_frame
            tf.word_wrap = True

            for item in content_items:
                p = tf.add_paragraph()
                p.text = item
                p.level = 0

                # Simple indentation logic
                if item.strip().startswith(("1.", "2.", "3.", "4.")):
                     p.level = 1

            format_body_text(body_box)

    # Save
    file_name = "AI_in_Pharmacovigilance_Themed.pptx"
    prs.save(file_name)
    print(f"Presentation saved successfully as {file_name}")

if __name__ == "__main__":
    create_presentation()
