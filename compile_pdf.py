import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas

# 1. Custom Canvas for Header, Footer and Page Numbering
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_elements(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_elements(self, page_count):
        # Cover page doesn't get headers/footers
        if self._pageNumber == 1:
            return
            
        self.saveState()
        
        # Header
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#475569")) # Slate 600
        self.drawString(36, 800, "PRODUCT TEARDOWN: Vocallabs.ai")
        self.setFont("Helvetica", 8)
        self.drawRightString(559, 800, "Submitted by Rajveer Singh Saggu  ·  31 May 2026")
        
        # Header separator line
        self.setStrokeColor(colors.HexColor("#CBD5E1")) # Slate 300
        self.setLineWidth(0.5)
        self.line(36, 792, 559, 792)
        
        # Footer
        self.setFont("Helvetica", 8)
        self.drawString(36, 36, "vocallabs.ai  ·  Product Intern Assignment 2026  ·  Hirring.ai portal")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(559, 36, page_text)
        
        # Footer separator line
        self.line(36, 48, 559, 48)
        
        self.restoreState()

# 2. Main Compilation function
def build_pdf():
    pdf_path = r"C:\Users\BIT\Downloads\Vocallabs_ProductTeardown_Rajveer.pdf"
    screenshot_dir = r"C:\Users\BIT\Vocallabs\screenshots"
    
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Paragraph Styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=28,
        leading=34,
        textColor=colors.HexColor('#0F172A'), # Slate 900
        alignment=TA_CENTER
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#475569'), # Slate 600
        alignment=TA_CENTER
    )
    
    section_title_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        textColor=colors.HexColor('#1E3A8A'), # Navy 800
        spaceAfter=8,
        keepWithNext=True
    )
    
    feedback_header_style = ParagraphStyle(
        'FeedbackHeader',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=17,
        textColor=colors.HexColor('#991B1B'), # Red 800
        spaceAfter=4,
        keepWithNext=True
    )
    
    subheading_style = ParagraphStyle(
        'SubSectionHeading',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=colors.HexColor('#1D4ED8'), # Blue 700
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#1E293B'), # Slate 800
        spaceAfter=4
    )
    
    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#1E293B'),
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=3
    )
    
    table_header_style = ParagraphStyle(
        'TableHeaderCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=TA_CENTER
    )
    
    table_cell_style = ParagraphStyle(
        'TableCellCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor('#1E293B')
    )
    
    table_cell_bold_style = ParagraphStyle(
        'TableCellBoldCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor('#1E293B')
    )
    
    table_cell_center_style = ParagraphStyle(
        'TableCellCenterCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor('#1E293B'),
        alignment=TA_CENTER
    )

    story = []
    
    # ------------------ PAGE 1: COVER PAGE ------------------
    story.append(Spacer(1, 100))
    story.append(Paragraph("PRODUCT INTERN ASSIGNMENT 2026", subtitle_style))
    story.append(Spacer(1, 15))
    story.append(Paragraph("PRODUCT TEARDOWN: VOCALLABS.AI", title_style))
    story.append(Spacer(1, 8))
    story.append(Paragraph("AI Voice Agents for Sales, Support & Booking", subtitle_style))
    story.append(Spacer(1, 60))
    
    # Metadata Box
    metadata_data = [
        [
            Paragraph("<b>Submitted for:</b>", table_cell_bold_style),
            Paragraph("Vocallabs.ai / Subspace.money Product Intern Assignment 2026", table_cell_style)
        ],
        [
            Paragraph("<b>Submitted by:</b>", table_cell_bold_style),
            Paragraph("Rajveer Singh Saggu", table_cell_style)
        ],
        [
            Paragraph("<b>Date:</b>", table_cell_bold_style),
            Paragraph("31 May 2026", table_cell_style)
        ],
        [
            Paragraph("<b>Methodology:</b>", table_cell_bold_style),
            Paragraph("Website & GitHub walkthrough, competitor benchmarking (VAPI, Retell, Bolna, Gnani), Porter's Five Forces, SWOT", table_cell_style)
        ],
        [
            Paragraph("<b>Product Pillars:</b>", table_cell_bold_style),
            Paragraph("UX / GTM, GTM & ICPs, Features / Services, Competitor Analysis, Potential Collaborations", table_cell_style)
        ],
        [
            Paragraph("<b>Evidence Basis:</b>", table_cell_bold_style),
            Paragraph("Walkthrough of vocallabs.ai, GitHub organization (vocal-sdk, n8n-nodes, vocalflow), Google Play listing (com.vocallabs.app), and competitor landscape.", table_cell_style)
        ]
    ]
    
    metadata_table = Table(metadata_data, colWidths=[90, 360])
    metadata_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#E2E8F0')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#F1F5F9')),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    
    story.append(metadata_table)
    story.append(PageBreak())
    
    # ------------------ PAGE 2: EXECUTIVE SUMMARY & COMPANY OVERVIEW ------------------
    story.append(Paragraph("Executive Summary", section_title_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "I analysed Vocallabs.ai as a real evaluator — walking through the homepage, live demos, onboarding flow, pricing page, Google Play listing, "
        "and the GitHub organisation (4 public repos: <i>vocal-sdk</i>, <i>n8n-nodes-vocallabs</i>, <i>vocalflow</i>, <i>chrome-extension-for-tab-recording</i>). "
        "I benchmarked against VAPI, Retell AI, Bolna, Gnani.ai, and Caller Digital.", body_style))
    story.append(Paragraph(
        "The central theme: Vocallabs has a real product, a real moat, and a credible India-first story — but five specific gaps are costing it leads, "
        "trust, and competitive positioning right now. The highest-impact fixes are GTM and visibility changes shippable in days, not sprints. "
        "Surfacing the product capability directly to developers and B2B operators is the key growth driver.", body_style))
    
    story.append(Spacer(1, 15))
    story.append(Paragraph("Company Overview & Stated Moats", section_title_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "Vocallabs.ai is an early-stage Bengaluru-based company (founded 2024) building full-stack AI voice agents for inbound and outbound "
        "business calls. The product spans: an Intelligent Call Flow Builder, hybrid AI↔live agent transitions, voice analytics beyond transcription "
        "(emotion, intent, tone), a React Native SDK for real-time voice calls over WebSocket, an official n8n community node, and a Chrome "
        "extension for tab recording.", body_style))
    story.append(Paragraph(
        "Founder Joey Dash left Subspace (bootstrapped, profitable, Rs 36.5 Cr ARR FY25) to go all-in on Vocallabs — a strong conviction signal. "
        "The startup sits at a key inflection point in the voice AI space, targeting localized workflows in the Indian market.", body_style))
    story.append(Paragraph(
        "<b>Stated Moats:</b><br/>"
        "1. <b>Full-Stack Ownership:</b> Design-to-analytics lifecycle flow builder reduces reliance on generic wrapper layers.<br/>"
        "2. <b>India-First language stack:</b> Deep language and accent tuning for local vernacular and Hinglish code-switching.<br/>"
        "3. <b>Data Flywheel:</b> Conversation intelligence at scale yields proprietary, hard-to-replicate dialect datasets.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 3: IDEAL CUSTOMER PROFILE (ICP) ------------------
    story.append(Paragraph("Ideal Customer Profile (ICP)", section_title_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "To maximize GTM efficiency, Vocallabs must align its messaging to the distinct customer groups that evaluate voice AI tools in India.", body_style))
    story.append(Spacer(1, 10))
    
    icp_headers = ["Segment", "Description", "Key Trigger", "Core Needs"]
    icp_rows = [
        [
            Paragraph("<b>Primary:</b><br/>Mid-market Indian B2B", table_cell_bold_style),
            Paragraph("50–500 employees running outbound sales, support, or appointment reminders. High call volume.", table_cell_style),
            Paragraph("Needs to reduce cost-per-call and automate repetitive calls.", table_cell_style),
            Paragraph("INR pricing, CRM sync, stable Indian accent tuning.", table_cell_style)
        ],
        [
            Paragraph("<b>Secondary:</b><br/>SMBs & Startups", table_cell_bold_style),
            Paragraph("Budget-conscious teams deploying AI SDRs or customer support agents without a dedicated call center.", table_cell_style),
            Paragraph("Evaluates based on self-serve speed and setup simplicity.", table_cell_style),
            Paragraph("No-code call flow builder, instant free trial, clear ROI.", table_cell_style)
        ],
        [
            Paragraph("<b>Developer:</b><br/>Integrators & Devs", table_cell_bold_style),
            Paragraph("Engineers integrating voice AI into mobile apps, websites, or automation workflows (n8n, Make).", table_cell_style),
            Paragraph("Building custom voice apps or tab recording features.", table_cell_style),
            Paragraph("API key signup, clean documentation, SDK quickstart guides.", table_cell_style)
        ],
        [
            Paragraph("<b>Emerging:</b><br/>Regional Providers", table_cell_bold_style),
            Paragraph("Clinics, gyms, local retail, and education centers automating appointment calls in regional Indian languages.", table_cell_style),
            Paragraph("Requires Hinglish/Hindi and local regulatory compliance.", table_cell_style),
            Paragraph("TRAI DLT registration support, regional dialects, local pricing.", table_cell_style)
        ]
    ]
    
    icp_table_data = [[Paragraph(f"<b>{h}</b>", table_header_style) for h in icp_headers]]
    for r in icp_rows:
        icp_table_data.append(r)
        
    icp_table = Table(icp_table_data, colWidths=[90, 150, 140, 140])
    icp_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')])
    ]))
    
    story.append(icp_table)
    story.append(PageBreak())
    
    # ------------------ PAGE 4: COMPETITOR LANDSCAPE ------------------
    story.append(Paragraph("Competitor Landscape", section_title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Benchmarked against five direct and adjacent competitors across voice AI infra, India-specific platforms, and global developer orchestrators.", body_style))
    story.append(Spacer(1, 6))
    
    comp_headers = ["Company", "Core Value Prop", "Pricing", "Biggest Weakness", "Vocallabs Edge"]
    comp_rows = [
        [
            Paragraph("<b>VAPI</b>", table_cell_bold_style),
            Paragraph("Voice AI infrastructure; instant API key; 500+ integrations; global scale.", table_cell_style),
            Paragraph("$0.05/min;<br/>free tier", table_cell_style),
            Paragraph("No regional Indian languages; USD only; lacks local compliance.", table_cell_style),
            Paragraph("India-tuned languages, local INR pricing, hybrid human takeover.", table_cell_style)
        ],
        [
            Paragraph("<b>Retell AI</b>", table_cell_bold_style),
            Paragraph("Clean developer dashboard; post-call analytics in UI; dev-first positioning.", table_cell_style),
            Paragraph("Free tier + usage-based USD rates", table_cell_style),
            Paragraph("English-first; no Indian language accent depth; USD only.", table_cell_style),
            Paragraph("Serves Indian SMBs needing Hinglish, regional accents, and local CRM pathways.", table_cell_style)
        ],
        [
            Paragraph("<b>Bolna</b>", table_cell_bold_style),
            Paragraph("India-first; lists language support; INR pricing; open-source core.", table_cell_style),
            Paragraph("INR-based; public per-minute pricing", table_cell_style),
            Paragraph("Less enterprise polish; limited post-call analytics depth.", table_cell_style),
            Paragraph("Deeper analytics (emotion, intent, tone) and native n8n node integration.", table_cell_style)
        ],
        [
            Paragraph("<b>Gnani.ai</b>", table_cell_bold_style),
            Paragraph("Enterprise voice AI; voice biometrics; Indian language NLU.", table_cell_style),
            Paragraph("Enterprise custom", table_cell_style),
            Paragraph("Long sales cycles; not accessible to SMBs; no self-serve sandbox.", table_cell_style),
            Paragraph("Accessible to SMBs via SDK, n8n node, and self-serve developer paths.", table_cell_style)
        ],
        [
            Paragraph("<b>Caller Digital</b>", table_cell_bold_style),
            Paragraph("India-focused; Hinglish guide; ROI calculator; SMB-friendly.", table_cell_style),
            Paragraph("SMB custom pricing", table_cell_style),
            Paragraph("Narrower developer feature set; limited voice analytics depth.", table_cell_style),
            Paragraph("Emotion/intent call analytics and open developer SDK layer.", table_cell_style)
        ]
    ]
    
    comp_table_data = [[Paragraph(f"<b>{h}</b>", table_header_style) for h in comp_headers]]
    for r in comp_rows:
        comp_table_data.append(r)
        
    comp_table = Table(comp_table_data, colWidths=[65, 125, 75, 125, 130])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')])
    ]))
    
    story.append(comp_table)
    story.append(Spacer(1, 10))
    story.append(Paragraph("Competitor Feature Matrix (Quantitative)", subheading_style))
    story.append(Spacer(1, 4))
    
    matrix_headers = ["Company", "Free Trial", "Pricing Visible", "India Languages", "Hybrid Handoff"]
    matrix_rows = [
        [
            Paragraph("<b>VAPI</b>", table_cell_bold_style),
            Paragraph("Yes (Sandbox)", table_cell_style),
            Paragraph("Yes (Public USD)", table_cell_style),
            Paragraph("No", table_cell_style),
            Paragraph("No", table_cell_style)
        ],
        [
            Paragraph("<b>Retell AI</b>", table_cell_bold_style),
            Paragraph("Yes (Sandbox)", table_cell_style),
            Paragraph("Yes (Public USD)", table_cell_style),
            Paragraph("No", table_cell_style),
            Paragraph("No", table_cell_style)
        ],
        [
            Paragraph("<b>Bolna</b>", table_cell_bold_style),
            Paragraph("Yes (Sandbox)", table_cell_style),
            Paragraph("Yes (Public INR)", table_cell_style),
            Paragraph("Yes (8+ Langs)", table_cell_style),
            Paragraph("No", table_cell_style)
        ],
        [
            Paragraph("<b>Gnani.ai</b>", table_cell_bold_style),
            Paragraph("No (Sales Gated)", table_cell_style),
            Paragraph("No (Enterprise Custom)", table_cell_style),
            Paragraph("Yes (12+ Langs)", table_cell_style),
            Paragraph("Yes", table_cell_style)
        ],
        [
            Paragraph("<b>Caller Digital</b>", table_cell_bold_style),
            Paragraph("No (Sales Gated)", table_cell_style),
            Paragraph("No (Enterprise Custom)", table_cell_style),
            Paragraph("Yes (Hinglish)", table_cell_style),
            Paragraph("No", table_cell_style)
        ],
        [
            Paragraph("<b>Vocallabs</b>", table_cell_bold_style),
            Paragraph("<b>No (Gated Demo)</b>", table_cell_bold_style),
            Paragraph("<b>No (Blank Page)</b>", table_cell_bold_style),
            Paragraph("<b>Yes (Partial Hinglish)</b>", table_cell_bold_style),
            Paragraph("<b>Yes (Opaque in GTM)</b>", table_cell_bold_style)
        ]
    ]
    
    matrix_table_data2 = [[Paragraph(f"<b>{h}</b>", table_header_style) for h in matrix_headers]]
    for r in matrix_rows:
        matrix_table_data2.append(r)
        
    feat_matrix_table = Table(matrix_table_data2, colWidths=[90, 100, 110, 110, 110])
    feat_matrix_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')])
    ]))
    story.append(feat_matrix_table)
    story.append(Spacer(1, 10))
    story.append(Paragraph("Strategic Implication", subheading_style))
    story.append(Paragraph(
        "Vocallabs' most defensible position is the combination of three capabilities no single competitor offers together: "
        "<b>India-tuned language/accent + hybrid AI↔human handoff + full post-call voice analytics</b>. "
        "VAPI and Retell have stronger developer mindshare globally; Bolna has stronger India GTM messaging. Vocallabs sits in the gap — "
        "technically deeper than Bolna, more India-relevant than VAPI. However, it is not communicating this clearly in its marketing and product.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 5: FEEDBACK PRIORITY MATRIX ------------------
    story.append(Paragraph("Feedback Priority Matrix", section_title_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "GTM and product optimizations categorized by impact and engineering effort to maximize early pipeline growth.", body_style))
    story.append(Spacer(1, 10))
    
    matrix_headers = ["#", "Feedback Item", "Pillar", "Impact", "Effort", "Priority"]
    matrix_rows = [
        [
            Paragraph("1", table_cell_center_style),
            Paragraph("<b>No Self-Serve Trial / Pricing Wall</b><br/>Gating the sandbox behind demo forms blocks developers.", table_cell_style),
            Paragraph("UX / GTM", table_cell_style),
            Paragraph("<font color='green'><b>High</b></font>", table_cell_center_style),
            Paragraph("<font color='green'><b>Low</b></font>", table_cell_center_style),
            Paragraph("<b>P0 (Ship this week)</b>", table_cell_center_style)
        ],
        [
            Paragraph("2", table_cell_center_style),
            Paragraph("<b>ICP Messaging Mismatch</b><br/>Clashing consumer app and enterprise B2B brand lanes.", table_cell_style),
            Paragraph("GTM & ICPs", table_cell_style),
            Paragraph("<font color='green'><b>High</b></font>", table_cell_center_style),
            Paragraph("<font color='green'><b>Low</b></font>", table_cell_center_style),
            Paragraph("<b>P0 (Ship this week)</b>", table_cell_center_style)
        ],
        [
            Paragraph("3", table_cell_center_style),
            Paragraph("<b>Voice Analytics Moat Invisible</b><br/>Emotion/intent capability has no visual proof.", table_cell_style),
            Paragraph("Features", table_cell_style),
            Paragraph("<font color='green'><b>High</b></font>", table_cell_center_style),
            Paragraph("Medium", table_cell_center_style),
            Paragraph("<b>P1 (Ship this sprint)</b>", table_cell_center_style)
        ],
        [
            Paragraph("4", table_cell_center_style),
            Paragraph("<b>India Language Moat Hidden</b><br/>Regional support and TRAI/DPDP compliance not showcased.", table_cell_style),
            Paragraph("Competitor", table_cell_style),
            Paragraph("<font color='green'><b>High</b></font>", table_cell_center_style),
            Paragraph("Medium", table_cell_center_style),
            Paragraph("<b>P1 (Ship this sprint)</b>", table_cell_center_style)
        ],
        [
            Paragraph("5", table_cell_center_style),
            Paragraph("<b>Hybrid Human Handoff Discoverability</b><br/>Escalation logic and WebSocket events are opaque.", table_cell_style),
            Paragraph("Features / GTM", table_cell_style),
            Paragraph("<font color='green'><b>High</b></font>", table_cell_center_style),
            Paragraph("Medium", table_cell_center_style),
            Paragraph("<b>P1 (Ship this sprint)</b>", table_cell_center_style)
        ]
    ]
    
    matrix_table_data = [[Paragraph(f"<b>{h}</b>", table_header_style) for h in matrix_headers]]
    for r in matrix_rows:
        matrix_table_data.append(r)
        
    matrix_table = Table(matrix_table_data, colWidths=[25, 200, 75, 70, 70, 80])
    matrix_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')])
    ]))
    
    story.append(matrix_table)
    story.append(Spacer(1, 20))
    story.append(Paragraph("Priority Guidelines:", subheading_style))
    story.append(Paragraph("· <b>P0</b>: Critical GTM blocks shippable in days; immediately unblocks conversion funnel.", bullet_style))
    story.append(Paragraph("· <b>P1</b>: Core differentiation features that require interface modifications or API doc updates.", bullet_style))
    story.append(Paragraph("· <b>P2</b>: Optimization and non-critical content strategy updates (backlogged).", bullet_style))
    story.append(PageBreak())
    
    # Helper to insert side-by-side images
    def get_image_row(img1, img2=None):
        im1_path = os.path.join(screenshot_dir, img1)
        # Check if files exist
        if not os.path.exists(im1_path):
            print(f"Error: {im1_path} does not exist.")
            return Spacer(1, 10)
        im1_obj = Image(im1_path, width=240, height=150)
        
        if img2:
            im2_path = os.path.join(screenshot_dir, img2)
            if not os.path.exists(im2_path):
                print(f"Error: {im2_path} does not exist.")
                return im1_obj
            im2_obj = Image(im2_path, width=240, height=150)
            img_table = Table([[im1_obj, im2_obj]], colWidths=[260, 260])
            img_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 0),
                ('TOPPADDING', (0,0), (-1,-1), 0),
            ]))
            return img_table
        else:
            # Centered single image
            im1_obj_large = Image(im1_path, width=380, height=210)
            img_table = Table([[im1_obj_large]], colWidths=[520])
            img_table.setStyle(TableStyle([
                ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ]))
            return img_table

    # ------------------ PAGE 6: FEEDBACK 1 ------------------
    story.append(Paragraph("01  No Self-Serve Trial / Pricing Wall", feedback_header_style))
    story.append(Paragraph("<b>Pillar:</b> UX & GTM  |  <b>Area:</b> Onboarding Flow / Conversion Gaps", subtitle_style))
    story.append(Spacer(1, 10))
    
    story.append(get_image_row("annotated_homepage.png", "annotated_booking.png"))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("<b>(a) Observed:</b>", subheading_style))
    story.append(Paragraph("· The primary CTA 'GET STARTED | 2 mins' routes directly to a Calendly-style demo booking form, preventing hands-on trial.", bullet_style))
    story.append(Paragraph("· The pricing page URL (<code>/pricing-policy</code>) renders a completely blank page, lacking any pricing plans or rates.", bullet_style))
    story.append(Paragraph("· GitHub repos show a developer SDK and n8n node, but no developer registration or API playground is linked from the homepage.", bullet_style))
    
    story.append(Paragraph("<b>(b) Problem:</b>", subheading_style))
    story.append(Paragraph("· Evaluators need to hear/experience voice agents before scheduling sales calls. Gating the sandbox causes high-intent drop-offs.", bullet_style))
    story.append(Paragraph("· A blank pricing page destroys trust immediately — prospects assume the product is either overpriced or not production-ready.", bullet_style))
    
    story.append(Paragraph("<b>(c) Ship Instead:</b>", subheading_style))
    story.append(Paragraph("· <b>Freemium Sandbox:</b> Offer 30 free minutes with instant sign-up and pre-built templates (e.g., booking reminder bot).", bullet_style))
    story.append(Paragraph("· <b>Transparent Range:</b> Display starting rates (e.g., 'Starting at ₹X/min · Enterprise custom') to reduce drop-offs.", bullet_style))
    story.append(Paragraph("· <b>Live Call Widget:</b> Embed a 'Call Demo Agent' widget directly in the hero section to show conversational quality instantly.", bullet_style))
    
    story.append(Paragraph("<b>Tradeoff & Measure:</b>", subheading_style))
    story.append(Paragraph("· <i>Tradeoff:</i> Freemium models introduce support and abuse risks. Mitigate with phone verification and strict API rate-limiting.", body_style))
    story.append(Paragraph("· <i>Measure:</i> Expected to improve conversion rate by reducing onboarding friction. Track: sandbox sign-ups and first-call completions.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 7: FEEDBACK 2 ------------------
    story.append(Paragraph("02  ICP Messaging Mismatch", feedback_header_style))
    story.append(Paragraph("<b>Pillar:</b> GTM & ICPs  |  <b>Area:</b> Positioning Copy & Social Proof Gaps", subtitle_style))
    story.append(Spacer(1, 10))
    
    story.append(get_image_row("annotated_homepage.png", "annotated_playstore.png"))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("<b>(a) Observed:</b>", subheading_style))
    story.append(Paragraph("· Homepage hero reads 'Transform your business with intelligent AI voice agents' — identical to generic US platforms.", bullet_style))
    story.append(Paragraph("· The Google Play listing describes Vocallabs as a consumer-facing app, conflicting with the enterprise B2B website.", bullet_style))
    story.append(Paragraph("· Zero Indian business logos, testimonials, or named case studies are visible on the website homepage.", bullet_style))
    
    story.append(Paragraph("<b>(b) Problem:</b>", subheading_style))
    story.append(Paragraph("· Evaluators need to see their vertical and use cases within the first 8 seconds. Generic copy makes Vocallabs feel undifferentiated.", bullet_style))
    story.append(Paragraph("· Brand clash between consumer Google Play listing and B2B SaaS website creates confusion on the true ICP.", bullet_style))
    
    story.append(Paragraph("<b>(c) Ship Instead:</b>", subheading_style))
    story.append(Paragraph("· <b>Localized Hero Copy:</b> Write a targeted tagline: 'Automate customer support and sales calls in Hindi and English — no agents needed.'", bullet_style))
    story.append(Paragraph("· <b>Brand Segmentation:</b> Separate the B2B SaaS marketing from the consumer app listing or remove the link from the main site.", bullet_style))
    story.append(Paragraph("· <b>Anonymized Social Proof:</b> Add data highlights (e.g., 'A Bengaluru D2C brand automated 2,000 daily sales calls') to build credibility.", bullet_style))
    
    story.append(Paragraph("<b>Tradeoff & Measure:</b>", subheading_style))
    story.append(Paragraph("· <i>Tradeoff:</i> Narrowing copy focus might alienate general leads. However, conversion quality from a focused Indian B2B segment outweighs generic traffic.", body_style))
    story.append(Paragraph("· <i>Measure:</i> Expected to improve homepage-to-demo conversion by tailoring copywriting to B2B operators.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 8: FEEDBACK 3 ------------------
    story.append(Paragraph("03  Voice Analytics Moat Invisible", feedback_header_style))
    story.append(Paragraph("<b>Pillar:</b> Features / Services  |  <b>Area:</b> Product Depth & Feature Showcasing", subtitle_style))
    story.append(Spacer(1, 10))
    
    story.append(get_image_row("annotated_pricing.png")) # Large centered image
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("<b>(a) Observed:</b>", subheading_style))
    story.append(Paragraph("· Stated voice analytics (emotion, intent, tone) are completely hidden. No screenshots or mock report is shown.", bullet_style))
    story.append(Paragraph("· The only detailed feature explanations exist in third-party Medium articles rather than the main marketing pages.", bullet_style))
    story.append(Paragraph("· GitHub SDK exposes lower-level byte statistics, but there is no documentation on what the analytics API returns.", bullet_style))
    
    story.append(Paragraph("<b>(b) Problem:</b>", subheading_style))
    story.append(Paragraph("· Claiming a proprietary analytics moat without visual proof is ineffective. Enterprise buyers evaluate platforms based on analytics quality.", bullet_style))
    story.append(Paragraph("· Leads are lost to competitors (like Retell AI) who display interactive dashboards and post-call reports.", bullet_style))
    
    story.append(Paragraph("<b>(c) Ship Instead:</b>", subheading_style))
    story.append(Paragraph("· <b>Mock Analytics Card:</b> Embed a sample post-call dashboard showing sentiment curves, intent tags, and transfer events.", bullet_style))
    story.append(Paragraph("· <b>Loom Walkthrough:</b> Pin a 30-second walkthrough showing a call moving from low-latency stream to NLU intent analytics.", bullet_style))
    story.append(Paragraph("· <b>API Schema:</b> Document the analytics payload schema (e.g. <code>sentiment_score</code>, <code>intent_category</code>) in developer docs.", bullet_style))
    
    story.append(Paragraph("<b>Tradeoff & Measure:</b>", subheading_style))
    story.append(Paragraph("· <i>Tradeoff:</i> Showcasing analytics UI before it is fully polished is a risk. A clean mockup card is preferable to keeping it invisible.", body_style))
    story.append(Paragraph("· <i>Measure:</i> Expected to improve qualified enterprise conversion by demonstrating analytical depth and compliance capabilities.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 9: FEEDBACK 4 ------------------
    story.append(Paragraph("04  India Language Moat Not Weaponised in GTM", feedback_header_style))
    story.append(Paragraph("<b>Pillar:</b> Competitor Analysis  |  <b>Area:</b> Regional Localization & Compliance", subtitle_style))
    story.append(Spacer(1, 10))
    
    story.append(get_image_row("annotated_homepage.png", "annotated_pricing.png"))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("<b>(a) Observed:</b>", subheading_style))
    story.append(Paragraph("· The site could be read as a US-market product — there is no list of supported Indian languages (Hindi, Tamil, Telugu, etc.).", bullet_style))
    story.append(Paragraph("· No regulatory badges or mentions of TRAI (DLT registration) or DPDP Act compliance, which are hard legal requirements in India.", bullet_style))
    story.append(Paragraph("· In contrast, competitor Bolna leads with 'Built for India' and lists supported regional languages in its hero copy.", bullet_style))
    
    story.append(Paragraph("<b>(b) Problem:</b>", subheading_style))
    story.append(Paragraph("· Outbound calling in India requires strict compliance. Lacking these trust signals causes corporate legal teams to instantly filter out the vendor.", bullet_style))
    story.append(Paragraph("· Lacking language lists and INR rates prevents Indian SMBs from verifying the unit economics and language compatibility.", bullet_style))
    
    story.append(Paragraph("<b>(c) Ship Instead:</b>", subheading_style))
    story.append(Paragraph("· <b>Localize Hero:</b> Write Indian language support directly into header: 'Tuned for Hinglish, Hindi, and 8+ regional languages.'", bullet_style))
    story.append(Paragraph("· <b>INR Price Signal:</b> Publish local starting rates (even a range) to signal alignment with local call-center budgets.", bullet_style))
    story.append(Paragraph("· <b>Compliance Badges:</b> Display clear DLT registration guide and DPDP compliance framework details on the landing page.", bullet_style))
    
    story.append(Paragraph("<b>Tradeoff & Measure:</b>", subheading_style))
    story.append(Paragraph("· <i>Tradeoff:</i> Double-down on India-first positioning might reduce traction among global buyers. However, winning India B2B is the primary goal.", body_style))
    story.append(Paragraph("· <i>Measure:</i> Expected to capture high-intent Indian B2B search traffic by leading with regional capabilities.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 10: FEEDBACK 5 ------------------
    story.append(Paragraph("05  Hybrid Human Handoff Discoverability", feedback_header_style))
    story.append(Paragraph("<b>Pillar:</b> Features & GTM  |  <b>Area:</b> Hybrid Takeover Workflows & Transparency", subtitle_style))
    story.append(Spacer(1, 10))
    
    story.append(get_image_row("annotated_github.png", "annotated_playstore.png"))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("<b>(a) Observed:</b>", subheading_style))
    story.append(Paragraph("· Vocallabs lists 'hybrid AI↔live agent transitions' as a core moat and features it in Play Store copy ('combines power of AI and human').", bullet_style))
    story.append(Paragraph("· However, the takeover mechanism is completely invisible on the main site. No workflow diagram or takeover triggers are displayed.", bullet_style))
    story.append(Paragraph("· Developer SDKs reference events but lack documentation on how escalation events route to live agent dashboards.", bullet_style))
    
    story.append(Paragraph("<b>(b) Problem:</b>", subheading_style))
    story.append(Paragraph("· Voice agent buyers are terrified of runaway agents. Hiding the human-in-the-loop fallback creates skepticism regarding production safety.", bullet_style))
    story.append(Paragraph("· If the handoff is opaque, evaluators assume the transition is high-latency or manual, undermining the core value of a hybrid system.", bullet_style))
    
    story.append(Paragraph("<b>(c) Ship Instead:</b>", subheading_style))
    story.append(Paragraph("· <b>Escalation Flow:</b> Show a simple visual workflow (AI Confidence Drop/Frustration Flag -> Agent Dashboard Alert -> WebSocket Takeover).", bullet_style))
    story.append(Paragraph("· <b>Live Takeover Metrics:</b> Show performance claims: 'Zero-latency WebSocket handover. Transition calls under 1.5 seconds.'", bullet_style))
    story.append(Paragraph("· <b>SDK Handoff Events:</b> Document the WebSocket payload and event hook (e.g. <code>onAgentTransferRequest</code>) in developer API references.", bullet_style))
    
    story.append(Paragraph("<b>Tradeoff & Measure:</b>", subheading_style))
    story.append(Paragraph("· <i>Tradeoff:</i> Showcasing the takeover fallback might signal that the AI agent is not fully autonomous. However, B2B operators value safety over autonomy.", body_style))
    story.append(Paragraph("· <i>Measure:</i> Expected to improve enterprise pipeline velocity by resolving customer support compliance concerns upfront.", body_style))
    story.append(PageBreak())
    
    # ------------------ PAGE 11: 30-DAY ROADMAP ------------------
    story.append(Paragraph("What I Would Ship First (30-Day Roadmap)", section_title_style))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        "A structured, operator-minded roadmap focused on high-leverage GTM and product visibility changes that require minimal engineering overhead but resolve the primary conversion bottlenecks.", body_style))
    story.append(Spacer(1, 15))
    
    roadmap_headers = ["Timeline", "Product Milestone", "Implementation Steps", "GTM & Conversion Rationale"]
    roadmap_rows = [
        [
            Paragraph("<b>Week 1</b>", table_cell_bold_style),
            Paragraph("Pricing Page & INR pricing options", table_cell_bold_style),
            Paragraph("· Update the blank <code>/pricing-policy</code> page.<br/>· Publish a basic tier (e.g., 'Starting at ₹4.50/min') alongside enterprise custom request detail.", table_cell_style),
            Paragraph("Resolves blank page trust issue; validates SMB/mid-market ICP unit economics immediately.", table_cell_style)
        ],
        [
            Paragraph("<b>Week 2</b>", table_cell_bold_style),
            Paragraph("Live call demo widget", table_cell_bold_style),
            Paragraph("· Embed a web-based 'Try a Live Call' button on the homepage.<br/>· Connect user's audio to a pre-defined outbound reminder flow.", table_cell_style),
            Paragraph("Removes Calendly booking barriers for developers; allows prospects to hear agent quality instantly.", table_cell_style)
        ],
        [
            Paragraph("<b>Week 3</b>", table_cell_bold_style),
            Paragraph("Analytics showcase section", table_cell_bold_style),
            Paragraph("· Add mock post-call report interface to the homepage.<br/>· Show sample outputs for sentiment, NLU intent classification, and handoffs.", table_cell_style),
            Paragraph("Provides visual proof of the analytics moat to convert enterprise prospects before sales calls.", table_cell_style)
        ],
        [
            Paragraph("<b>Week 4</b>", table_cell_bold_style),
            Paragraph("India localized home page positioning", table_cell_bold_style),
            Paragraph("· Rewrite hero copy to list regional language support.<br/>· Display regulatory compliance badges (TRAI DLT, DPDP Act consent).", table_cell_style),
            Paragraph("Differentiates from US competitors; passes corporate procurement legal filters at first glance.", table_cell_style)
        ]
    ]
    
    roadmap_table_data = [[Paragraph(f"<b>{h}</b>", table_header_style) for h in roadmap_headers]]
    for r in roadmap_rows:
        roadmap_table_data.append(r)
        
    roadmap_table = Table(roadmap_table_data, colWidths=[65, 125, 180, 150])
    roadmap_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')])
    ]))
    
    story.append(roadmap_table)
    story.append(PageBreak())
    
    # ------------------ PAGE 12: CLOSING NOTE ------------------
    story.append(Spacer(1, 100))
    story.append(Paragraph("Closing Note", section_title_style))
    story.append(Spacer(1, 15))
    story.append(Paragraph(
        "Vocallabs has a real product, a real moat, and a credible founding story. The five gaps identified in this teardown "
        "are not existential — they are actionable UX, copy, and positioning modifications shippable in weeks, not quarters.", body_style))
    story.append(Paragraph(
        "By implementing the P0 sandboxing and positioning changes, Vocallabs can capture high-intent B2B developers and SMB operators "
        "who are currently bouncing off the Calendly gating mechanism and blank pages. Adding visibility to the voice analytics NLU and "
        "hybrid takeover workflows closes the trust gap needed to win enterprise accounts.", body_style))
    story.append(Paragraph(
        "These recommendations stem from a hands-on walkthrough of the vocallabs.ai codebase repos, app store distribution, competitor "
        "positioning landscape, and current site layouts. If I join Vocallabs, these are the high-impact growth items I would push to build and ship.", body_style))
    
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "<i>Appendix available on request containing walkthrough screenshots, competitor benchmarking notes, and product exploration logs.</i>", body_style))
    
    story.append(Spacer(1, 50))
    
    # Signature Block
    sig_data = [
        [Paragraph("<b>Rajveer Singh Saggu</b>", table_cell_bold_style)],
        [Paragraph("Product Intern Applicant — Vocallabs.ai", table_cell_style)],
        [Paragraph("Submitted via Hirring.ai portal", table_cell_style)],
        [Paragraph("31 May 2026", table_cell_style)]
    ]
    sig_table = Table(sig_data, colWidths=[300])
    sig_table.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(sig_table)
    
    # Build PDF
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF built successfully at: {pdf_path}")

if __name__ == "__main__":
    build_pdf()
