import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Modern Executive Color Palette
    DARK_NAVY   = RGBColor(11, 25, 44)     # #0B192C Deep Background / Hero
    HEADER_NAVY = RGBColor(15, 23, 42)     # #0F172A Slate 900
    SLATE_BG    = RGBColor(248, 250, 252)  # #F8FAFC Clean Canvas
    CARD_BG     = RGBColor(255, 255, 255)  # White Card
    CARD_BORDER = RGBColor(203, 213, 225)  # #CBD5E1 Slate 300
    CARD_SUBTLE = RGBColor(241, 245, 249)  # #F1F5F9 Slate 100
    PRIMARY_BLUE= RGBColor(37, 99, 235)    # #2563EB Electric Royal Blue
    ACCENT_TEAL = RGBColor(13, 148, 136)   # #0D9488 Teal / Success
    ACCENT_AMBER= RGBColor(217, 119, 6)    # #D97706 Warm Amber
    ACCENT_RED  = RGBColor(225, 29, 72)    # #E11D48 Rose / Challenge
    TEXT_DARK   = RGBColor(30, 41, 59)     # #1E293B Slate 800
    TEXT_MUTED  = RGBColor(100, 116, 139)  # #64748B Slate 500
    WHITE       = RGBColor(255, 255, 255)

    def add_slide_header(slide, title_text, category="KLEIT ECE • MINI-PROJECT DEMO"):
        # Background
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = SLATE_BG
        bg.line.fill.background()

        # Top Accent Line
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.1))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = PRIMARY_BLUE
        top_bar.line.fill.background()

        # Header Box
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.9))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_cat = tf.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = PRIMARY_BLUE
        p_cat.font.name = "Segoe UI"

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = HEADER_NAVY
        p_title.font.name = "Segoe UI"
        p_title.space_before = Pt(2)

        # Footer
        footer = slide.shapes.add_textbox(Inches(0.8), Inches(7.08), Inches(11.733), Inches(0.3))
        ftf = footer.text_frame
        ftf.word_wrap = True
        ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
        fp = ftf.paragraphs[0]
        fp.text = "KLE Institute of Technology, Hubballi  |  Department of ECE  |  College Bus Tracking System"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = TEXT_MUTED
        fp.font.name = "Segoe UI"

    # ==========================================================
    # SLIDE 1: TITLE SLIDE (Clean Executive Dark Theme)
    # ==========================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = DARK_NAVY
    bg1.line.fill.background()

    # Top Accent Strip
    acc = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    acc.fill.solid()
    acc.fill.fore_color.rgb = ACCENT_AMBER
    acc.line.fill.background()

    # College Title Header
    c_box = s1.shapes.add_textbox(Inches(1.0), Inches(0.65), Inches(11.333), Inches(1.1))
    ctf = c_box.text_frame
    ctf.word_wrap = True
    ctf.margin_left = ctf.margin_top = ctf.margin_right = ctf.margin_bottom = 0

    p_col = ctf.paragraphs[0]
    p_col.text = "KLE INSTITUTE OF TECHNOLOGY, HUBBALLI"
    p_col.alignment = PP_ALIGN.CENTER
    p_col.font.size = Pt(16)
    p_col.font.bold = True
    p_col.font.color.rgb = ACCENT_AMBER
    p_col.font.name = "Segoe UI"

    p_dept = ctf.add_paragraph()
    p_dept.text = "Department of Electronics & Communication Engineering  •  VTU Affiliated"
    p_dept.alignment = PP_ALIGN.CENTER
    p_dept.font.size = Pt(12)
    p_dept.font.color.rgb = RGBColor(148, 163, 184)
    p_dept.font.name = "Segoe UI"
    p_dept.space_before = Pt(3)

    # Hero Title Box
    h_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.9), Inches(11.333), Inches(1.8))
    h_box.fill.solid()
    h_box.fill.fore_color.rgb = RGBColor(19, 38, 68)
    h_box.line.color.rgb = PRIMARY_BLUE
    h_box.line.width = Pt(1.5)
    htf = h_box.text_frame
    htf.word_wrap = True
    htf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p_tag = htf.paragraphs[0]
    p_tag.text = "5TH SEMESTER ECE MINI-PROJECT"
    p_tag.alignment = PP_ALIGN.CENTER
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = RGBColor(147, 197, 253)
    p_tag.font.name = "Segoe UI"

    p_hero = htf.add_paragraph()
    p_hero.text = "College Bus Tracking System with a Live Dashboard"
    p_hero.alignment = PP_ALIGN.CENTER
    p_hero.font.size = Pt(25)
    p_hero.font.bold = True
    p_hero.font.color.rgb = WHITE
    p_hero.font.name = "Segoe UI"
    p_hero.space_before = Pt(4)

    # Team & Guide Side-by-Side Cards
    team_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.0), Inches(6.8), Inches(2.7))
    team_card.fill.solid()
    team_card.fill.fore_color.rgb = RGBColor(15, 30, 54)
    team_card.line.color.rgb = RGBColor(51, 65, 85)
    team_card.line.width = Pt(1)
    tcf = team_card.text_frame
    tcf.word_wrap = True
    tcf.margin_left = Inches(0.3)
    tcf.margin_top = Inches(0.22)

    p_th = tcf.paragraphs[0]
    p_th.text = "PROJECT TEAM (TEAM 4)"
    p_th.font.size = Pt(12)
    p_th.font.bold = True
    p_th.font.color.rgb = ACCENT_AMBER
    p_th.font.name = "Segoe UI"

    team_members = [
        ("Aditya N Shadaguppi", "2KE25EC400"),
        ("Ayan Ainaf", "2KE25EC402"),
        ("Mahesh B Achagond", "2KE25EC411"),
        ("Manikant T Gabbur", "2KE25EC412")
    ]
    for name, usn in team_members:
        p_m = tcf.add_paragraph()
        p_m.text = f"{name}   •   {usn}"
        p_m.font.size = Pt(13)
        p_m.font.color.rgb = WHITE
        p_m.font.name = "Segoe UI"
        p_m.space_before = Pt(5)

    # Guide Card
    guide_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.1), Inches(4.0), Inches(4.233), Inches(2.7))
    guide_card.fill.solid()
    guide_card.fill.fore_color.rgb = RGBColor(15, 30, 54)
    guide_card.line.color.rgb = RGBColor(51, 65, 85)
    guide_card.line.width = Pt(1)
    gcf = guide_card.text_frame
    gcf.word_wrap = True
    gcf.margin_left = Inches(0.3)
    gcf.margin_top = Inches(0.22)

    p_gh = gcf.paragraphs[0]
    p_gh.text = "PROJECT GUIDE"
    p_gh.font.size = Pt(12)
    p_gh.font.bold = True
    p_gh.font.color.rgb = ACCENT_AMBER
    p_gh.font.name = "Segoe UI"

    p_gn = gcf.add_paragraph()
    p_gn.text = "Mrs. Hema Soujanya"
    p_gn.font.size = Pt(17)
    p_gn.font.bold = True
    p_gn.font.color.rgb = WHITE
    p_gn.font.name = "Segoe UI"
    p_gn.space_before = Pt(8)

    p_gd = gcf.add_paragraph()
    p_gd.text = "Assistant Professor\nDepartment of ECE\nKLEIT, Hubballi"
    p_gd.font.size = Pt(12)
    p_gd.font.color.rgb = RGBColor(148, 163, 184)
    p_gd.font.name = "Segoe UI"
    p_gd.space_before = Pt(6)

    s1.notes_slide.notes_text_frame.text = (
        "Good morning/afternoon respected Guide Mrs. Hema Soujanya ma'am and evaluators. "
        "We are team members Aditya, Ayan, Mahesh, and Manikant from 5th semester ECE. "
        "Today we are demonstrating our mini-project: 'College Bus Tracking System with a Live Dashboard'. "
        "Our goal is to solve the daily commuting uncertainty for KLEIT students with zero-cost open-source tools and IoT telematics."
    )

    # ==========================================================
    # SLIDE 2: PROBLEM DEFINITION (Concise, Powerful, 3 Cards)
    # ==========================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_slide_header(s2, "Problem Definition & Commuting Bottlenecks")

    problems = [
        ("01", "Missed Buses & Attendance Loss", ACCENT_RED,
         "• Arriving 2 minutes late causes students to miss their morning bus entirely.\n\n"
         "• Leads to missed lab sessions, academic attendance loss, and costly auto-rickshaw rides."),

        ("02", "Blind Waiting & Overcrowding", ACCENT_AMBER,
         "• Uncertainty forces students to leave 40 mins early and wait in harsh weather.\n\n"
         "• Overcrowding Paradox: Students crowd onto full buses, completely unaware that an empty bus is trailing 5 mins behind."),

        ("03", "Communication Hazards & High Cost", PRIMARY_BLUE,
         "• Students frantically call drivers while they are steering through Hubballi traffic.\n\n"
         "• Commercial GPS fleet trackers cost >₹25,000 per bus with recurring monthly fees.")
    ]

    c_width = Inches(3.64)
    c_gap = Inches(0.4)
    left_x = Inches(0.8)

    for i, (badge, title, col, text) in enumerate(problems):
        card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_x + i * (c_width + c_gap), Inches(1.6), c_width, Inches(5.1))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1.5)
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.3)
        ctf.margin_top = Inches(0.3)

        # Badge
        p_num = ctf.paragraphs[0]
        p_num.text = f"PAIN POINT {badge}"
        p_num.font.size = Pt(11)
        p_num.font.bold = True
        p_num.font.color.rgb = col
        p_num.font.name = "Segoe UI"

        # Title
        p_t = ctf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = HEADER_NAVY
        p_t.font.name = "Segoe UI"
        p_t.space_before = Pt(8)

        # Content
        p_b = ctf.add_paragraph()
        p_b.text = text
        p_b.font.size = Pt(13)
        p_b.font.color.rgb = TEXT_DARK
        p_b.font.name = "Segoe UI"
        p_b.space_before = Pt(14)

    s2.notes_slide.notes_text_frame.text = (
        "In this slide, we outline the three major problems faced by our students: "
        "First, arriving just 2 minutes late causes missed labs. "
        "Second, waiting 40 minutes blindly, or forcing themselves onto crowded buses without knowing another bus is coming behind. "
        "Third, dangerous phone calls to drivers during traffic. Commercial systems cost over 25,000 rupees, making an in-house solution essential."
    )

    # ==========================================================
    # SLIDE 3: ABSTRACT (Executive Punchy Layout)
    # ==========================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_slide_header(s3, "Project Abstract")

    # Hero Quote Box
    hero_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.55), Inches(11.733), Inches(1.35))
    hero_box.fill.solid()
    hero_box.fill.fore_color.rgb = RGBColor(238, 242, 255)
    hero_box.line.color.rgb = PRIMARY_BLUE
    hero_box.line.width = Pt(1.5)
    htf = hero_box.text_frame
    htf.word_wrap = True
    htf.margin_left = Inches(0.35)
    htf.margin_right = Inches(0.35)
    htf.margin_top = Inches(0.18)

    p_hq = htf.paragraphs[0]
    p_hq.text = "CORE PROPOSITION"
    p_hq.font.size = Pt(10)
    p_hq.font.bold = True
    p_hq.font.color.rgb = PRIMARY_BLUE
    p_hq.font.name = "Segoe UI"

    p_ht = htf.add_paragraph()
    p_ht.text = "An end-to-end, low-cost IoT and Web Telematics Platform engineered for KLEIT, streaming real-time bus locations with sub-3-second latency and zero recurring map licensing fees."
    p_ht.font.size = Pt(14.5)
    p_ht.font.bold = True
    p_ht.font.color.rgb = HEADER_NAVY
    p_ht.font.name = "Segoe UI"
    p_ht.space_before = Pt(3)

    # 3 Strategic Pillars
    pillars = [
        ("Dual Ingestion Strategy", PRIMARY_BLUE,
         "• Dedicated IoT hardware (ESP32 + 4G LTE + GPS).\n\n"
         "• Driver smartphone PWA acts as a seamless zero-cost backup, guaranteeing 100% operational uptime."),

        ("Zero-Cost Mapping Stack", ACCENT_TEAL,
         "• Built with React 19 and Leaflet with OpenStreetMap tiles.\n\n"
         "• Replaces expensive commercial Google Maps SDKs with responsive, mobile-first performance."),

        ("Institutional Security", ACCENT_AMBER,
         "• Enforces strict Firebase domain validation (@kleit.ac.in).\n\n"
         "• Role-Based Access Control (RBAC) securely separating Students, Drivers, and Fleet Administrators.")
    ]

    p_width = Inches(3.64)
    p_gap = Inches(0.4)

    for i, (title, col, body) in enumerate(pillars):
        p_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i * (p_width + p_gap), Inches(3.15), p_width, Inches(3.6))
        p_card.fill.solid()
        p_card.fill.fore_color.rgb = CARD_BG
        p_card.line.color.rgb = CARD_BORDER
        p_card.line.width = Pt(1.5)
        ptf = p_card.text_frame
        ptf.word_wrap = True
        ptf.margin_left = ptf.margin_right = Inches(0.3)
        ptf.margin_top = Inches(0.25)

        # Top strip indicator
        p_title = ptf.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(15)
        p_title.font.bold = True
        p_title.font.color.rgb = col
        p_title.font.name = "Segoe UI"

        p_desc = ptf.add_paragraph()
        p_desc.text = body
        p_desc.font.size = Pt(13)
        p_desc.font.color.rgb = TEXT_DARK
        p_desc.font.name = "Segoe UI"
        p_desc.space_before = Pt(12)

    s3.notes_slide.notes_text_frame.text = (
        "Our abstract is built around three pillars: "
        "First, dual-mode tracking: hardware tracker plus smartphone fallback for zero downtime. "
        "Second, zero-cost mapping using React 19 and OpenStreetMap. "
        "Third, institutional security restricting access strictly to verified @kleit.ac.in users."
    )

    # ==========================================================
    # SLIDE 4: LITERATURE SURVEY & FIELD STUDY
    # ==========================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_slide_header(s4, "Literature Survey & Campus Field Study")

    # Left: IEEE Review
    card_l = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.66), Inches(5.1))
    card_l.fill.solid()
    card_l.fill.fore_color.rgb = CARD_BG
    card_l.line.color.rgb = PRIMARY_BLUE
    card_l.line.width = Pt(1.5)
    ltf = card_l.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_right = Inches(0.3)
    ltf.margin_top = Inches(0.25)

    p_lh = ltf.paragraphs[0]
    p_lh.text = "PART A: IEEE & JOURNAL FINDINGS"
    p_lh.font.size = Pt(11)
    p_lh.font.bold = True
    p_lh.font.color.rgb = PRIMARY_BLUE
    p_lh.font.name = "Segoe UI"

    lit_items = [
        ("Reactive Web Sockets over Polling:",
         "IEEE papers confirm that event-driven Web Socket streams (Firebase Firestore) reduce mobile battery consumption by 65% compared to periodic HTTP polling."),
        ("Modern 4G LTE over Sunset 2G/GPRS:",
         "Legacy GSM modules (SIM800L) face carrier shutdowns. Upgrading to 4G LTE (A7670C) ensures multi-year operational reliability."),
        ("The Hybrid Ingestion Gap:",
         "Existing research focuses strictly on either costly hardware boxes or theoretical simulations—lacking a practical hybrid fail-safe architecture.")
    ]
    for head, text in lit_items:
        p1 = ltf.add_paragraph()
        p1.text = f"✔  {head}"
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = HEADER_NAVY
        p1.font.name = "Segoe UI"
        p1.space_before = Pt(10)

        p2 = ltf.add_paragraph()
        p2.text = text
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_DARK
        p2.font.name = "Segoe UI"
        p2.space_before = Pt(3)

    # Right: Ground Survey
    card_r = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.866), Inches(1.6), Inches(5.66), Inches(5.1))
    card_r.fill.solid()
    card_r.fill.fore_color.rgb = CARD_BG
    card_r.line.color.rgb = ACCENT_AMBER
    card_r.line.width = Pt(1.5)
    rtf = card_r.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_right = Inches(0.3)
    rtf.margin_top = Inches(0.25)

    p_rh = rtf.paragraphs[0]
    p_rh.text = "PART B: KLEIT GROUND SURVEY"
    p_rh.font.size = Pt(11)
    p_rh.font.bold = True
    p_rh.font.color.rgb = ACCENT_AMBER
    p_rh.font.name = "Segoe UI"

    survey_items = [
        ("Student Commute Survey:",
         "78% of surveyed day-scholars confirmed missing their bus 2–3 times per semester. 90% stated they would take a trailing bus if live occupancy/location was visible."),
        ("Direct Driver Interviews (5 Drivers):",
         "KLEIT drivers stated that answering calls while steering through Airport Road is dangerous and illegal. They strongly preferred an automated, one-tap 'Start Trip' interface."),
        ("Verified GPS Ground Coordinates:",
         "Accurately mapped campus entrance (15.35091°N, 75.08221°E) and bus parking lot (15.35382°N, 75.08258°E) for precise geofencing.")
    ]
    for head, text in survey_items:
        p1 = rtf.add_paragraph()
        p1.text = f"✔  {head}"
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = HEADER_NAVY
        p1.font.name = "Segoe UI"
        p1.space_before = Pt(10)

        p2 = rtf.add_paragraph()
        p2.text = text
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_DARK
        p2.font.name = "Segoe UI"
        p2.space_before = Pt(3)

    s4.notes_slide.notes_text_frame.text = (
        "In this slide, we bridge academic literature with local field reality: "
        "Literature proves that WebSockets cut mobile battery consumption by 65% and 4G modules are essential today. "
        "Our ground survey of KLEIT students revealed that 78% miss buses, and our interviews with 5 campus bus drivers proved that phone calls while driving are hazardous. "
        "We also verified exact campus GPS coordinates."
    )

    # ==========================================================
    # SLIDE 5: OBJECTIVES (Clean 4 Core Action Verbs)
    # ==========================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_slide_header(s5, "Project Objectives")

    core_objectives = [
        ("TRACK", "Real-Time Telemetry Stream",
         "Capture GPS coordinates every 3 seconds and sync instantly to the cloud with sub-second latency.",
         PRIMARY_BLUE),

        ("BUILD", "Low-Cost Hardware & PWA",
         "Engineer an affordable IoT module (ESP32 + 4G LTE) backed by a driver smartphone PWA for fail-safe zero downtime.",
         ACCENT_TEAL),

        ("SECURE", "Campus Domain Authentication",
         "Restrict system access exclusively to verified @kleit.ac.in emails with role-based security rules.",
         ACCENT_AMBER),

        ("BALANCE", "Fleet Load Optimization",
         "Display trailing buses to prevent passenger overcrowding and provide transport admins with total fleet visibility.",
         RGBColor(147, 51, 234)) # Purple
    ]

    for idx, (verb, title, desc, color) in enumerate(core_objectives):
        row = idx // 2
        col = idx % 2
        o_left = Inches(0.8) + col * Inches(6.0)
        o_top  = Inches(1.6) + row * Inches(2.6)

        card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, o_left, o_top, Inches(5.7), Inches(2.35))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1.5)

        # Left color indicator
        strip = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, o_left, o_top, Inches(0.18), Inches(2.35))
        strip.fill.solid()
        strip.fill.fore_color.rgb = color
        strip.line.fill.background()

        otf = card.text_frame
        otf.word_wrap = True
        otf.margin_left = Inches(0.4)
        otf.margin_top = Inches(0.25)
        otf.margin_right = Inches(0.25)

        p_v = otf.paragraphs[0]
        p_v.text = f"{verb}  •  {title}"
        p_v.font.size = Pt(16)
        p_v.font.bold = True
        p_v.font.color.rgb = HEADER_NAVY
        p_v.font.name = "Segoe UI"

        p_d = otf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(13)
        p_d.font.color.rgb = TEXT_DARK
        p_d.font.name = "Segoe UI"
        p_d.space_before = Pt(8)

    s5.notes_slide.notes_text_frame.text = (
        "Our objectives are crisp and action-oriented: "
        "1. TRACK: 3-second live telemetric streaming. "
        "2. BUILD: Low-cost IoT hardware with smartphone fail-safe. "
        "3. SECURE: Strict college-domain authentication. "
        "4. BALANCE: Distribute passenger loads across trailing buses."
    )

    # ==========================================================
    # SLIDE 6: EXISTING VS PROPOSED SYSTEM (Clean High-Contrast Table)
    # ==========================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_slide_header(s6, "Existing System vs. Proposed System")

    t_shape = s6.shapes.add_table(5, 3, Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.1))
    tbl = t_shape.table
    tbl.columns[0].width = Inches(2.5)
    tbl.columns[1].width = Inches(4.616)
    tbl.columns[2].width = Inches(4.616)

    col_headers = ["Parameter", "Existing Manual System", "Our Proposed Solution"]
    for c_idx, h_text in enumerate(col_headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = HEADER_NAVY
        cell.text_frame.word_wrap = True
        cell.text_frame.margin_left = Inches(0.18)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.font.name = "Segoe UI"

    table_data = [
        ("Tracking Mode", "Manual phone calls to drivers & static paper schedules", "Sub-3-second live GPS telematics streamed via WebSockets"),
        ("ETA & Visibility", "Total guesswork; unpredictable 30+ min waiting", "Live Leaflet map with real-time ETA & auto-fit bounds"),
        ("Fleet Awareness", "Zero visibility of trailing buses; severe overcrowding", "Multi-bus switcher displays trailing buses to balance load"),
        ("System Cost", "Commercial systems exceed ₹25,000 + monthly SIM fees", "DIY IoT unit under ₹5,100 + 100% free open-source software")
    ]

    for r_idx, (param, old, new) in enumerate(table_data):
        row = r_idx + 1
        # Param
        c0 = tbl.cell(row, 0)
        c0.fill.solid()
        c0.fill.fore_color.rgb = CARD_SUBTLE
        c0.text_frame.margin_left = Inches(0.18)
        p0 = c0.text_frame.paragraphs[0]
        p0.text = param
        p0.font.size = Pt(13)
        p0.font.bold = True
        p0.font.color.rgb = HEADER_NAVY
        p0.font.name = "Segoe UI"

        # Old
        c1 = tbl.cell(row, 1)
        c1.fill.solid()
        c1.fill.fore_color.rgb = WHITE
        c1.text_frame.margin_left = Inches(0.18)
        p1 = c1.text_frame.paragraphs[0]
        p1.text = f"❌  {old}"
        p1.font.size = Pt(12)
        p1.font.color.rgb = TEXT_DARK
        p1.font.name = "Segoe UI"

        # New
        c2 = tbl.cell(row, 2)
        c2.fill.solid()
        c2.fill.fore_color.rgb = RGBColor(238, 242, 255)
        c2.text_frame.margin_left = Inches(0.18)
        p2 = c2.text_frame.paragraphs[0]
        p2.text = f"✔  {new}"
        p2.font.size = Pt(12)
        p2.font.bold = True
        p2.font.color.rgb = PRIMARY_BLUE
        p2.font.name = "Segoe UI"

    s6.notes_slide.notes_text_frame.text = (
        "Here is a side-by-side comparison. "
        "We replace manual phone calls with 3-second live tracking. "
        "We replace guesswork with interactive maps. "
        "We replace overcrowding with fleet awareness. "
        "And we cut costs from 25,000 rupees down to an affordable 5,000-rupee one-time investment."
    )

    # ==========================================================
    # SLIDE 7: BLOCK DIAGRAM & ARCHITECTURE (Clean 3-Stage Pipeline)
    # ==========================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_slide_header(s7, "System Block Diagram & Architecture")

    stages = [
        ("STAGE 1: BUS TELEMETRY", PRIMARY_BLUE, Inches(0.8),
         [
             ("IoT Hardware Node (Primary)", "• Neo-M8N GPS Module\n• ESP32 Microcontroller\n• A7670C 4G LTE Telematics\n• LM2596 Power Regulation"),
             ("Driver Smartphone PWA (Backup)", "• HTML5 watchPosition Geolocation\n• 3-Second Throttled Writes\n• Guarantees Zero Downtime")
         ]),

        ("STAGE 2: CLOUD & SECURITY", ACCENT_AMBER, Inches(4.8),
         [
             ("Firebase Authentication", "• Strict @kleit.ac.in Domain Lock\n• Role-Based Access Control\n  (Student, Driver, Admin)"),
             ("Cloud Firestore NoSQL", "• Collection: 'buses/{busId}'\n• Fields: lat, lng, active, time\n• Reactive onSnapshot WebSockets")
         ]),

        ("STAGE 3: CLIENT DASHBOARDS", ACCENT_TEAL, Inches(8.8),
         [
             ("Student Live View (Mobile-First)", "• React 19 + Tailwind CSS v4\n• Leaflet & OpenStreetMap Tiles\n• Auto-fit Campus & Bus Bounds"),
             ("Admin Fleet Console", "• Fleet-wide Monitoring of 5 Buses\n• Driver & Route Allocations\n• Anomaly & Stale Signal Alerts")
         ])
    ]

    for stage_title, col, left, cards in stages:
        # Stage Container
        container = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.6), Inches(3.733), Inches(5.1))
        container.fill.solid()
        container.fill.fore_color.rgb = CARD_BG
        container.line.color.rgb = col
        container.line.width = Pt(1.5)
        ctf = container.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.2)
        ctf.margin_left = Inches(0.2)
        ctf.margin_right = Inches(0.2)

        p_sh = ctf.paragraphs[0]
        p_sh.text = stage_title
        p_sh.alignment = PP_ALIGN.CENTER
        p_sh.font.size = Pt(12)
        p_sh.font.bold = True
        p_sh.font.color.rgb = col
        p_sh.font.name = "Segoe UI"

        # Cards inside stage
        for idx, (c_title, c_text) in enumerate(cards):
            c_top = Inches(2.2) + idx * Inches(2.25)
            sub_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + Inches(0.2), c_top, Inches(3.333), Inches(2.05))
            sub_card.fill.solid()
            sub_card.fill.fore_color.rgb = CARD_SUBTLE
            sub_card.line.color.rgb = CARD_BORDER
            sub_card.line.width = Pt(1)
            sctf = sub_card.text_frame
            sctf.word_wrap = True
            sctf.margin_left = sctf.margin_right = Inches(0.2)
            sctf.margin_top = Inches(0.15)

            p_ct = sctf.paragraphs[0]
            p_ct.text = c_title
            p_ct.font.size = Pt(12)
            p_ct.font.bold = True
            p_ct.font.color.rgb = HEADER_NAVY
            p_ct.font.name = "Segoe UI"

            p_cb = sctf.add_paragraph()
            p_cb.text = c_text
            p_cb.font.size = Pt(10.5)
            p_cb.font.color.rgb = TEXT_DARK
            p_cb.font.name = "Segoe UI"
            p_cb.space_before = Pt(4)

    s7.notes_slide.notes_text_frame.text = (
        "This is our block diagram divided into 3 clean stages: "
        "Stage 1 on the bus: Telemetry is gathered either by our ESP32 IoT module or the driver's phone PWA. "
        "Stage 2 in the cloud: Firebase validates the @kleit.ac.in domain and Firestore synchronizes the location every 3 seconds. "
        "Stage 3 on the client side: Students view the bus live on an OpenStreetMap Leaflet layer, while the transport admin oversees all 5 buses."
    )

    # ==========================================================
    # SLIDE 8: HARDWARE & SOFTWARE SPECIFICATIONS
    # ==========================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_slide_header(s8, "Hardware & Software Specifications")

    # Left: Hardware Budget Table
    hw_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.66), Inches(5.1))
    hw_box.fill.solid()
    hw_box.fill.fore_color.rgb = CARD_BG
    hw_box.line.color.rgb = CARD_BORDER
    hw_box.line.width = Pt(1.5)
    htf = hw_box.text_frame
    htf.word_wrap = True
    htf.margin_left = htf.margin_right = Inches(0.3)
    htf.margin_top = Inches(0.2)

    p_hh = htf.paragraphs[0]
    p_hh.text = "HARDWARE PROTOTYPE & BUDGET"
    p_hh.font.size = Pt(12)
    p_hh.font.bold = True
    p_hh.font.color.rgb = PRIMARY_BLUE
    p_hh.font.name = "Segoe UI"

    hw_table_shape = s8.shapes.add_table(8, 2, Inches(1.0), Inches(2.1), Inches(5.26), Inches(4.3))
    htbl = hw_table_shape.table
    htbl.columns[0].width = Inches(3.86)
    htbl.columns[1].width = Inches(1.4)

    hw_costs = [
        ("A7670C 4G LTE High-Speed GSM", "₹1,860"),
        ("Neo-M8N High-Precision GPS", "₹870"),
        ("ESP32 Microcontroller Board", "₹400"),
        ("Li-ion Battery Pack (3250mAh, 50C)", "₹1,625"),
        ("LM2596 DC-DC Buck Converters × 2", "₹124"),
        ("Passive Components (Capacitors, Diode)", "₹14"),
        ("Delivery & Online Sourcing", "₹200"),
        ("TOTAL INVESTMENT (₹848 / teammate)", "₹5,093")
    ]
    for r_idx, (comp, cost) in enumerate(hw_costs):
        is_total = (r_idx == 7)
        c0 = htbl.cell(r_idx, 0)
        c1 = htbl.cell(r_idx, 1)

        bg_c = RGBColor(238, 242, 255) if is_total else (WHITE if r_idx % 2 == 0 else CARD_SUBTLE)
        c0.fill.solid()
        c0.fill.fore_color.rgb = bg_c
        c1.fill.solid()
        c1.fill.fore_color.rgb = bg_c

        c0.text_frame.margin_left = Inches(0.1)
        c1.text_frame.margin_right = Inches(0.1)

        p0 = c0.text_frame.paragraphs[0]
        p0.text = comp
        p0.font.size = Pt(11) if not is_total else Pt(11.5)
        p0.font.bold = is_total
        p0.font.color.rgb = PRIMARY_BLUE if is_total else HEADER_NAVY
        p0.font.name = "Segoe UI"

        p1 = c1.text_frame.paragraphs[0]
        p1.text = cost
        p1.font.size = Pt(11) if not is_total else Pt(11.5)
        p1.font.bold = is_total
        p1.font.color.rgb = PRIMARY_BLUE if is_total else HEADER_NAVY
        p1.font.name = "Segoe UI"
        p1.alignment = PP_ALIGN.RIGHT

    # Right: Software Stack
    sw_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.866), Inches(1.6), Inches(5.66), Inches(5.1))
    sw_box.fill.solid()
    sw_box.fill.fore_color.rgb = CARD_BG
    sw_box.line.color.rgb = CARD_BORDER
    sw_box.line.width = Pt(1.5)
    stf = sw_box.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_right = Inches(0.3)
    stf.margin_top = Inches(0.2)

    p_sh = stf.paragraphs[0]
    p_sh.text = "FULL-STACK SOFTWARE & CLOUD"
    p_sh.font.size = Pt(12)
    p_sh.font.bold = True
    p_sh.font.color.rgb = ACCENT_TEAL
    p_sh.font.name = "Segoe UI"

    sw_items = [
        ("React 19 + Vite", "Component architecture with fast Hot Module Replacement and minimal bundle size."),
        ("Tailwind CSS v4", "Mobile-first utility design with dynamic viewport units (h-dvh) for seamless mobile web app rendering."),
        ("Leaflet + OpenStreetMap", "100% open-source interactive mapping with zero paid API key dependencies."),
        ("Firebase Auth & Firestore", "Secured @kleit.ac.in domain login + sub-3-second reactive WebSocket synchronizations.")
    ]
    for name, desc in sw_items:
        p1 = stf.add_paragraph()
        p1.text = f"✔  {name}"
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = HEADER_NAVY
        p1.font.name = "Segoe UI"
        p1.space_before = Pt(8)

        p2 = stf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_DARK
        p2.font.name = "Segoe UI"
        p2.space_before = Pt(2)

    s8.notes_slide.notes_text_frame.text = (
        "Here are our specifications: "
        "Our hardware prototype costs 5,093 rupees in total, split equally among our team members. "
        "On the software side, we use React 19, Tailwind CSS v4, Leaflet with OpenStreetMap, and Firebase. "
        "This gives us zero recurring software fees and institutional security."
    )

    # ==========================================================
    # SLIDE 9: METHODOLOGY & CURRENT STATUS (Milestone Flow)
    # ==========================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_slide_header(s9, "Methodology & Development Status")

    milestones = [
        ("PHASE 1: SCAFFOLD & MAPS", "STATUS: COMPLETED", ACCENT_TEAL,
         "• Mobile-first React 19 + Tailwind v4 setup.\n\n"
         "• Leaflet map integration with verified campus coordinates.\n\n"
         "• Auto-fit bounds dynamically framing college and bus markers."),

        ("PHASE 2: REAL-TIME STREAMING", "STATUS: COMPLETED", ACCENT_TEAL,
         "• Firebase Auth enforcing @kleit.ac.in domain restrictions.\n\n"
         "• Driver PWA streaming live GPS every 3 seconds.\n\n"
         "• Verified with successful live demo video recording."),

        ("PHASE 3: ADMIN & MULTI-BUS", "STATUS: IN PROGRESS", ACCENT_AMBER,
         "• Centralized Admin dashboard for all 5 buses.\n\n"
         "• Trailing bus visibility to balance student loads.\n\n"
         "• Perf-board hardware soldering & power circuit assembly."),

        ("PHASE 4: SPEED ETA & HOSTING", "STATUS: UPCOMING", PRIMARY_BLUE,
         "• Speed-based dynamic ETA calculations.\n\n"
         "• Weatherproof hardware casing for on-bus installation.\n\n"
         "• SSL production deployment on Firebase Hosting.")
    ]

    m_width = Inches(2.72)
    m_gap = Inches(0.28)

    for i, (title, status, col, desc) in enumerate(milestones):
        card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i * (m_width + m_gap), Inches(1.6), m_width, Inches(5.1))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1.5)

        # Top status badge
        badge = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i * (m_width + m_gap), Inches(1.6), m_width, Inches(0.55))
        badge.fill.solid()
        badge.fill.fore_color.rgb = col
        badge.line.fill.background()
        btf = badge.text_frame
        btf.margin_top = Inches(0.12)
        p_badge = btf.paragraphs[0]
        p_badge.text = status
        p_badge.alignment = PP_ALIGN.CENTER
        p_badge.font.size = Pt(11)
        p_badge.font.bold = True
        p_badge.font.color.rgb = WHITE
        p_badge.font.name = "Segoe UI"

        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_top = Inches(0.75)
        ctf.margin_left = ctf.margin_right = Inches(0.2)

        p_t = ctf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = HEADER_NAVY
        p_t.font.name = "Segoe UI"

        p_b = ctf.add_paragraph()
        p_b.text = desc
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = TEXT_DARK
        p_b.font.name = "Segoe UI"
        p_b.space_before = Pt(10)

    s9.notes_slide.notes_text_frame.text = (
        "Our methodology follows four structured phases. "
        "Phases 1 and 2 are 100% complete: we set up the map, implemented domain login, and verified live GPS streaming with a recorded demo video. "
        "We are actively working on Phase 3: multi-bus admin management and hardware assembly. "
        "Phase 4 will deliver dynamic speed-based ETA and final cloud hosting."
    )

    # ==========================================================
    # SLIDE 10: EXPECTED RESULTS & PROJECT IMPACT (4 Punchy Cards)
    # ==========================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_slide_header(s10, "Expected Results & Project Impact")

    results = [
        ("< 3s LATENCY", "Sub-3-Second Live Tracking", PRIMARY_BLUE,
         "• Real-time bus gliding across OpenStreetMap with zero lag.\n\n"
         "• Eliminates frantic phone calls and uncertain group messaging."),

        ("ZERO MISSES", "Eliminate Missed Morning Buses", ACCENT_TEAL,
         "• Students leave home precisely when the bus approaches their sector.\n\n"
         "• Prevents missed laboratory sessions and morning attendance penalties."),

        ("BALANCED", "Fleet Load Optimization", ACCENT_AMBER,
         "• Students can see trailing buses, preventing overcrowding on the lead bus.\n\n"
         "• Improves commuter comfort and road transit safety across all 5 buses."),

        ("ZERO COST", "100% Free Open-Source Stack", RGBColor(147, 51, 234),
         "• Zero paid map APIs and zero proprietary vendor licensing.\n\n"
         "• Easily replicable and maintainable for our college transport department.")
    ]

    for idx, (metric, title, col, text) in enumerate(results):
        row = idx // 2
        col_idx = idx % 2
        r_left = Inches(0.8) + col_idx * Inches(6.0)
        r_top  = Inches(1.6) + row * Inches(2.6)

        card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, r_left, r_top, Inches(5.7), Inches(2.35))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1.5)

        # Header Pill
        pill = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, r_left, r_top, Inches(5.7), Inches(0.48))
        pill.fill.solid()
        pill.fill.fore_color.rgb = col
        pill.line.fill.background()
        ptf = pill.text_frame
        ptf.margin_left = Inches(0.25)
        ptf.margin_top = Inches(0.1)

        p_pill = ptf.paragraphs[0]
        p_pill.text = f"{metric}  •  {title.upper()}"
        p_pill.font.size = Pt(11)
        p_pill.font.bold = True
        p_pill.font.color.rgb = WHITE
        p_pill.font.name = "Segoe UI"

        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.3)
        ctf.margin_top = Inches(0.65)

        p_desc = ctf.paragraphs[0]
        p_desc.text = text
        p_desc.font.size = Pt(12)
        p_desc.font.color.rgb = TEXT_DARK
        p_desc.font.name = "Segoe UI"

    s10.notes_slide.notes_text_frame.text = (
        "In conclusion, our project achieves four key outcomes: "
        "Sub-3-second live tracking without phone calls; "
        "Zero missed morning buses; "
        "Balanced student passenger distribution; "
        "And 100% free open-source infrastructure. "
        "Thank you Mrs. Hema Soujanya ma'am and evaluators. We are now ready to begin the live demo!"
    )

    out_file = os.path.abspath("College_Bus_Tracking_System_Demo.pptx")
    prs.save(out_file)
    print(f"SUCCESS: Modernized presentation saved to {out_file}")

if __name__ == "__main__":
    create_deck()
