"""
Builds the 10-slide mini-project demo deck (16:9).

Run:   python build_deck.py
Out:   College_Bus_Tracking_System_Demo_FINAL.pptx

 1  Title
 2  Problem definition
 3  Abstract
 4  Literature survey + field survey
 5  Objectives
 6  Existing system vs proposed system
 7  Block diagram + data flow
 8  Hardware / software requirements
 9  Methodology & preliminary work
10  Expected results
"""

import os

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

# ----------------------------------------------------------------------------
# Design tokens - change the look of the whole deck from here
# ----------------------------------------------------------------------------
FONT = "Arial"

NAVY = RGBColor(0x0B, 0x1F, 0x3A)       # headings, dark bands
NAVY_SOFT = RGBColor(0x12, 0x29, 0x4A)  # cards on the dark title slide
ROYAL = RGBColor(0x1E, 0x40, 0xAF)      # accent rule, arrows
SKY = RGBColor(0x25, 0x63, 0xEB)        # kicker text
LIGHT = RGBColor(0xF6, 0xF8, 0xFC)      # page background
CARD = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xDF, 0xE6, 0xF0)
DARK = RGBColor(0x1E, 0x29, 0x3B)       # body text
MUTED = RGBColor(0x64, 0x74, 0x8B)      # captions
TINT = RGBColor(0xEE, 0xF2, 0xFF)       # pale blue fill
GREEN = RGBColor(0x05, 0x96, 0x69)
AMBER = RGBColor(0xD9, 0x77, 0x06)
RED = RGBColor(0xDC, 0x26, 0x26)

SW, SH = 13.333, 7.5  # slide size in inches (16:9)

# Transition played between slides. Options: fade, push, wipe, cover, split.
# Speed: slow, med, fast.
TRANSITION_STYLE = "fade"
TRANSITION_SPEED = "med"


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return box


def para(tf, text, size=11, bold=False, color=DARK, before=0, after=0,
         align=PP_ALIGN.LEFT, first=False, italic=False, spacing=None):
    """Add one paragraph. Use first=True only for the first paragraph of a frame."""
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(before)
    p.space_after = Pt(after)
    if spacing:
        p.line_spacing = spacing
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = FONT
    run.font.color.rgb = color
    return p


def rect(slide, x, y, w, h, fill=None, line=None, lw=1.0, radius=0.06,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, pad=0.0):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE and radius is not None:
        try:
            shp.adjustments[0] = radius
        except (IndexError, ValueError):
            pass
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(lw)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(pad)
    return shp


def card(slide, x, y, w, h, fill=CARD, line=BORDER, lw=1.0, pad=0.22):
    return rect(slide, x, y, w, h, fill=fill, line=line, lw=lw, pad=pad)


def arrow(slide, x1, y1, x2, y2, color=ROYAL, width=1.75):
    """Straight connector with a filled arrow head at the end point."""
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    conn.shadow.inherit = False
    conn.line.color.rgb = color
    conn.line.width = Pt(width)
    ln = conn.line._get_or_add_ln()
    ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))
    return conn


def line(slide, x1, y1, x2, y2, color, width=0.75, round_cap=True):
    """Plain straight line (no arrow head)."""
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    conn.shadow.inherit = False
    conn.line.color.rgb = color
    conn.line.width = Pt(width)
    if round_cap:
        conn.line._get_or_add_ln().set("cap", "rnd")
    return conn


def page(slide, title, kicker, number):
    """Background, header and footer used by slides 2-10."""
    rect(slide, 0, 0, SW, SH, fill=LIGHT, shape=MSO_SHAPE.RECTANGLE)
    rect(slide, 0, 0, SW, 0.1, fill=NAVY, shape=MSO_SHAPE.RECTANGLE)

    kick = textbox(slide, 0.75, 0.33, 11.8, 0.26)
    para(kick.text_frame, kicker.upper(), 9, True, SKY, first=True)

    head = textbox(slide, 0.75, 0.58, 11.8, 0.6)
    para(head.text_frame, title, 24, True, NAVY, first=True)

    rect(slide, 0.75, 1.25, 1.05, 0.05, fill=ROYAL, shape=MSO_SHAPE.RECTANGLE)

    rect(slide, 0.75, 7.02, 11.83, 0.014, fill=BORDER, shape=MSO_SHAPE.RECTANGLE)
    foot = textbox(slide, 0.75, 7.10, 9.8, 0.25)
    para(foot.text_frame,
         "KLE Institute of Technology, Hubballi  •  Dept. of ECE  •  Mini-Project Demo",
         8.5, False, MUTED, first=True)
    num = textbox(slide, 11.6, 7.10, 0.98, 0.25)
    para(num.text_frame, f"{number} / 10", 8.5, True, MUTED, first=True, align=PP_ALIGN.RIGHT)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def add_transition(slide, kind="fade", speed="med"):
    """Slide transition, played when moving from this slide to the next.

    python-pptx has no API for transitions, so the <p:transition> element is
    written into the slide XML directly. PowerPoint needs it after
    <p:clrMapOvr> and before <p:timing>.
    """
    sld = slide._element
    for old in sld.findall(qn("p:transition")):
        sld.remove(old)

    variants = {
        "fade": ("fade", {}),
        "push": ("push", {"dir": "l"}),
        "wipe": ("wipe", {"dir": "l"}),
        "cover": ("cover", {"dir": "l"}),
        "split": ("split", {"orient": "horz"}),
    }
    tag, attrs = variants.get(kind, variants["fade"])

    trans = sld.makeelement(qn("p:transition"), {"spd": speed})
    trans.append(trans.makeelement(qn("p:" + tag), attrs))

    anchor = sld.find(qn("p:clrMapOvr"))
    if anchor is None:
        anchor = sld.find(qn("p:cSld"))
    anchor.addnext(trans)


def add_table(slide, x, y, col_widths, row_heights):
    shp = slide.shapes.add_table(
        len(row_heights), len(col_widths), Inches(x), Inches(y),
        Inches(sum(col_widths)), Inches(sum(row_heights)),
    )
    tbl = shp.table
    for i, w in enumerate(col_widths):
        tbl.columns[i].width = Inches(w)
    for i, h in enumerate(row_heights):
        tbl.rows[i].height = Inches(h)
    return tbl


def fill_cell(cell, text, fill, color=DARK, size=9.5, bold=False,
              align=PP_ALIGN.LEFT, pad=0.12):
    cell.fill.solid()
    cell.fill.fore_color.rgb = fill
    cell.margin_left = cell.margin_right = Inches(pad)
    cell.margin_top = cell.margin_bottom = Inches(0.04)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = FONT
    run.font.color.rgb = color


# ----------------------------------------------------------------------------
# Deck
# ----------------------------------------------------------------------------
def build():
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    blank = prs.slide_layouts[6]

    # ========================================================================
    # 1 - TITLE
    # ========================================================================
    s = prs.slides.add_slide(blank)
    rect(s, 0, 0, SW, SH, fill=NAVY, shape=MSO_SHAPE.RECTANGLE)

    # --- faint "map" texture behind the right half -----------------------
    GRID_BG = RGBColor(0x12, 0x2E, 0x4E)
    gx = 6.95
    while gx < SW:
        line(s, gx, 0, gx, SH, GRID_BG, 0.6)
        gx += 0.62
    gy = 0.32
    while gy < SH:
        line(s, 6.95, gy, SW, gy, GRID_BG, 0.6)
        gy += 0.62

    rect(s, 0, 0, SW, 0.14, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)

    # --- left: identity and title ---------------------------------------
    org = textbox(s, 0.85, 0.55, 7.0, 0.28)
    para(org.text_frame, "KLE INSTITUTE OF TECHNOLOGY, HUBBALLI", 11, True, AMBER, first=True)

    dept = textbox(s, 0.85, 0.83, 7.0, 0.26)
    para(dept.text_frame,
         "Dept. of Electronics & Communication Engineering   |   VTU, Belagavi",
         9.5, False, RGBColor(0x94, 0xA3, 0xB8), first=True)

    chip = rect(s, 0.85, 1.28, 3.42, 0.32, fill=RGBColor(0x13, 0x2F, 0x52),
                line=RGBColor(0x2A, 0x5A, 0x8C), radius=0.5, pad=0.0)
    ctf = chip.text_frame
    ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(ctf, "MINI-PROJECT DEMONSTRATION  •  5TH SEMESTER", 8.5, True,
         RGBColor(0xFD, 0xE6, 0x8A), first=True, align=PP_ALIGN.CENTER)

    t1 = textbox(s, 0.85, 1.72, 7.2, 0.68)
    para(t1.text_frame, "COLLEGE BUS", 42, True, CARD, first=True)

    t2 = textbox(s, 0.85, 2.30, 7.2, 0.68)
    para(t2.text_frame, "TRACKING SYSTEM", 42, True, RGBColor(0x93, 0xC5, 0xFD), first=True)

    sub = textbox(s, 0.85, 3.02, 6.4, 0.62)
    para(sub.text_frame,
         "A live dashboard for our five college buses - see the bus on the map "
         "before you leave home.",
         12.5, False, RGBColor(0xCB, 0xD5, 0xE1), first=True, spacing=1.2)

    rect(s, 0.85, 3.78, 1.2, 0.05, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)

    lbl = textbox(s, 0.85, 4.02, 4.0, 0.24)
    para(lbl.text_frame, "TEAM MEMBERS", 9, True, AMBER, first=True)

    members = [
        ("Aditya N Shadaguppi", "2KE25EC400"),
        ("Ayan Ainaf", "2KE25EC402"),
        ("Mahesh B Achagond", "2KE25EC411"),
        ("Manikant T Gabbur", "2KE25EC412"),
    ]
    for i, (name, usn) in enumerate(members):
        x = 0.85 + (i % 2) * 3.1
        y = 4.30 + (i // 2) * 0.62
        nm = textbox(s, x, y, 2.95, 0.26)
        para(nm.text_frame, name, 11.5, True, CARD, first=True)
        un = textbox(s, x, y + 0.25, 2.95, 0.22)
        para(un.text_frame, usn, 9, False, RGBColor(0x93, 0xC5, 0xFD), first=True)

    gl = textbox(s, 0.85, 5.62, 4.0, 0.24)
    para(gl.text_frame, "PROJECT GUIDE", 9, True, AMBER, first=True)

    gn = textbox(s, 0.85, 5.84, 4.6, 0.32)
    para(gn.text_frame, "Mrs. Hema Soujanya", 13.5, True, CARD, first=True)

    addr = textbox(s, 0.85, 6.78, 8.4, 0.25)
    para(addr.text_frame, "Opp. Airport, Gokul Road, Hubballi - 580027, Karnataka",
         9, False, RGBColor(0x7C, 0x8B, 0xA3), first=True)

    # --- right: live map card --------------------------------------------
    MAP_BG = RGBColor(0x0F, 0x2A, 0x47)
    MAP_LINE = RGBColor(0x1D, 0x44, 0x6B)
    SOFT_BLUE = RGBColor(0x93, 0xC5, 0xFD)

    rect(s, 7.95, 1.22, 4.65, 3.55, fill=MAP_BG, line=RGBColor(0x2A, 0x5A, 0x8C),
         lw=1.2, radius=0.05, pad=0.0)

    # card header
    h1 = textbox(s, 8.15, 1.32, 2.6, 0.24)
    para(h1.text_frame, "MALAPRABHA", 9.5, True, CARD, first=True)
    h2 = textbox(s, 8.15, 1.53, 2.9, 0.2)
    para(h2.text_frame, "KLE - BVB   •   KA 63 A6099", 7.2, False,
         RGBColor(0x7F, 0xA6, 0xCC), first=True)

    live = rect(s, 11.42, 1.33, 0.9, 0.24, fill=RED, radius=0.5, pad=0.0)
    ltf = live.text_frame
    ltf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(ltf, "LIVE", 7, True, CARD, first=True, align=PP_ALIGN.CENTER)

    # map grid inside the card
    gx = 8.13
    while gx < 12.42:
        line(s, gx, 1.86, gx, 4.32, MAP_LINE, 0.5, round_cap=False)
        gx += 0.5
    gy = 1.86
    while gy < 4.33:
        line(s, 8.13, gy, 12.42, gy, MAP_LINE, 0.5, round_cap=False)
        gy += 0.49

    # the route
    route = [(8.30, 4.10), (9.05, 3.80), (9.55, 3.28), (10.30, 3.10),
             (10.95, 2.52), (11.55, 2.42), (11.95, 2.18)]
    for (ax, ay), (bx, by) in zip(route, route[1:]):
        line(s, ax, ay, bx, by, RGBColor(0x3B, 0x82, 0xF6), 2.5)

    # stops
    for (px, py) in route:
        rect(s, px - 0.055, py - 0.055, 0.11, 0.11, fill=SOFT_BLUE,
             shape=MSO_SHAPE.OVAL, radius=None)

    # parking marker
    rect(s, 8.18, 3.99, 0.26, 0.26, fill=CARD, radius=0.25, pad=0.0)
    p_txt = textbox(s, 8.18, 4.03, 0.26, 0.18)
    para(p_txt.text_frame, "P", 8, True, NAVY, first=True, align=PP_ALIGN.CENTER)

    # campus marker
    rect(s, 11.84, 2.07, 0.22, 0.22, fill=CARD, shape=MSO_SHAPE.OVAL, radius=None)
    rect(s, 11.90, 2.13, 0.10, 0.10, fill=NAVY, shape=MSO_SHAPE.OVAL, radius=None)
    lab2 = textbox(s, 11.53, 2.32, 0.95, 0.18)
    para(lab2.text_frame, "Campus", 6.5, False, RGBColor(0x7F, 0xA6, 0xCC), first=True,
         align=PP_ALIGN.CENTER)

    # live bus marker (white dot with a pulse ring)
    rect(s, 10.03, 2.83, 0.54, 0.54, fill=None, line=RGBColor(0x25, 0x63, 0xEB), lw=1.0,
         shape=MSO_SHAPE.OVAL, radius=None)
    rect(s, 10.11, 2.91, 0.38, 0.38, fill=CARD, shape=MSO_SHAPE.OVAL, radius=None)
    rect(s, 10.22, 3.02, 0.16, 0.16, fill=RGBColor(0x25, 0x63, 0xEB),
         shape=MSO_SHAPE.OVAL, radius=None)

    st = textbox(s, 8.15, 4.40, 4.0, 0.22)
    para(st.text_frame, "Status: moving   •   ETA 6 min to campus", 8, False, SOFT_BLUE,
         first=True)

    # three small facts under the card
    facts = [("5", "college buses"), ("3 s", "update interval"), ("Rs. 0", "software cost")]
    for i, (value, label) in enumerate(facts):
        x = 7.95 + i * 1.58
        shp = rect(s, x, 4.98, 1.45, 0.78, fill=MAP_BG, line=RGBColor(0x2A, 0x5A, 0x8C),
                   lw=1.0, pad=0.0)
        tf = shp.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para(tf, value, 14, True, CARD, first=True, align=PP_ALIGN.CENTER)
        para(tf, label, 7.2, False, RGBColor(0x7F, 0xA6, 0xCC), before=1,
             align=PP_ALIGN.CENTER)

    notes(s, "Good morning. We are Aditya, Ayan, Mahesh and Manikant from 5th semester ECE, "
             "guided by Mrs. Hema Soujanya. Our mini-project is a college bus tracking system "
             "with a live dashboard. In the next few minutes we will show the problem, our design, "
             "and a live demo of the working app.")

    # ========================================================================
    # 2 - PROBLEM DEFINITION
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Problem Definition", "Why this project is needed", 2)

    problems = [
        ("01", "A two-minute delay costs a lab",
         "• Traffic on Airport Road and Gokul Road changes every day, but the bus leaves at a fixed time.\n"
         "• A student who reaches the stop two minutes late finds the bus already gone.\n"
         "• The only fallback is an auto or a city bus - late entry, lost attendance, extra cost.",
         RED),
        ("02", "Blind waiting and full buses",
         "• With no live information, students leave home very early and then wait 20-30 minutes.\n"
         "• They do not know that a second bus on the same road is only a few minutes behind.\n"
         "• So the first bus becomes dangerously full while the next bus runs half empty.",
         AMBER),
        ("03", "No safe way to ask",
         "• Today the only source of information is a phone call to the driver or to a friend.\n"
         "• The driver is driving through Hubballi traffic and cannot (and should not) answer.\n"
         "• There is no ETA for a student's own stop and no record of where the bus actually was.",
         ROYAL),
    ]

    cw, gap = 3.711, 0.35
    for i, (num, title, body, col) in enumerate(problems):
        x = 0.75 + i * (cw + gap)
        box = card(s, x, 1.5, cw, 4.15, pad=0.26)
        btf = box.text_frame
        para(btf, num, 20, True, col, first=True)
        para(btf, title, 14, True, NAVY, before=3)
        para(btf, body, 10, False, DARK, before=12, spacing=1.35)

    strip = rect(s, 0.75, 5.95, 11.833, 0.72, fill=TINT,
                 line=RGBColor(0xC7, 0xD2, 0xFE), pad=0.0)
    stf = strip.text_frame
    stf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(stf, "Net effect:  lost class time  •  unsafe boarding  •  no travel data for the transport office",
         11.5, True, NAVY, first=True, align=PP_ALIGN.CENTER)

    notes(s, "Students either reach the stop late and miss the bus, or reach early and wait without "
             "knowing where the bus is. Because nobody knows about the second bus, everyone boards "
             "the first one. And the only way to ask is a phone call, which is unsafe while driving. "
             "The transport office also has no data about where the buses actually went.")

    # ========================================================================
    # 3 - ABSTRACT
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Abstract", "What we are building, in one page", 3)

    left = card(s, 0.75, 1.5, 7.55, 5.25, pad=0.3)
    ltf = left.text_frame
    para(ltf, "THE SYSTEM IN SHORT", 9.5, True, SKY, first=True)
    points = [
        ("Problem",
         "five college buses run with no live tracking, so students guess and miss the bus."),
        ("Goal",
         "a low-cost live tracking system built for our own fleet, not a commercial product."),
        ("On-bus node",
         "ESP32 + Neo-M8N GPS + A7670C 4G module reads the position and uploads it to Firebase."),
        ("Backup source",
         "the driver's phone streams GPS from the browser, so tracking never stops."),
        ("Real-time cloud",
         "Firestore stores each bus as {lat, lng, active, updatedAt} and pushes every change "
         "instantly."),
        ("Dashboard",
         "mobile-first React + Leaflet map with a status card and a rough ETA, open only to "
         "@kleit.ac.in accounts."),
    ]
    for label, text in points:
        p = ltf.add_paragraph()
        p.space_before = Pt(14)
        p.line_spacing = 1.2
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(int(Inches(0.24))))
        pPr.set("indent", str(int(-Inches(0.24))))

        dot = p.add_run()
        dot.text = "•  "
        dot.font.size = Pt(11.2)
        dot.font.bold = True
        dot.font.name = FONT
        dot.font.color.rgb = SKY

        lab = p.add_run()
        lab.text = label
        lab.font.size = Pt(11.2)
        lab.font.bold = True
        lab.font.name = FONT
        lab.font.color.rgb = NAVY

        dash = p.add_run()
        dash.text = "  \u2014  "
        dash.font.size = Pt(10.8)
        dash.font.name = FONT
        dash.font.color.rgb = MUTED

        body = p.add_run()
        body.text = text
        body.font.size = Pt(10.8)
        body.font.name = FONT
        body.font.color.rgb = DARK
    para(ltf,
         "Status: phases 1 and 2 (map, login, driver broadcast, student live view) are working; the "
         "hardware node and the admin dashboard are in progress.",
         10, True, ROYAL, before=10, spacing=1.25)

    right = card(s, 8.55, 1.5, 4.033, 5.25, fill=TINT,
                 line=RGBColor(0xC7, 0xD2, 0xFE), pad=0.28)
    rtf = right.text_frame
    para(rtf, "AT A GLANCE", 9.5, True, ROYAL, first=True)
    facts = [
        ("5", "college buses to track"),
        ("3 s", "typical update interval"),
        ("Rs. 5,093", "total hardware cost"),
        ("@kleit.ac.in", "only allowed domain"),
        ("3", "roles: student, driver, admin"),
        ("Rs. 0", "recurring map / API fee"),
    ]
    for value, label in facts:
        p = rtf.add_paragraph()
        p.space_before = Pt(10)
        r1 = p.add_run()
        r1.text = value
        r1.font.size = Pt(15)
        r1.font.bold = True
        r1.font.name = FONT
        r1.font.color.rgb = NAVY
        p2 = rtf.add_paragraph()
        r2 = p2.add_run()
        r2.text = label
        r2.font.size = Pt(9.5)
        r2.font.name = FONT
        r2.font.color.rgb = MUTED

    notes(s, "The abstract in plain words: our college runs five buses with no live tracking, so "
             "students guess. We are building a cheap tracker - a small hardware node on the bus, "
             "and the driver's phone as a backup - that sends the position to Firebase every three "
             "seconds. Students see it on a map in the browser, and only college email accounts "
             "can log in.")

    # ========================================================================
    # 4 - LITERATURE + FIELD SURVEY
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Literature Survey & Field Survey", "What papers say, and what our campus told us", 4)

    lit = card(s, 0.75, 1.5, 5.55, 5.25, pad=0.28)
    ltf = lit.text_frame
    para(ltf, "A.  LITERATURE REVIEW (SUMMARY)", 9.5, True, SKY, first=True)
    lit_items = [
        ("Low-cost GPS tracking units",
         "Published vehicle-tracking work commonly pairs a GPS receiver with a GSM/4G module and a "
         "microcontroller, and reports position accuracy of a few metres in open sky."),
        ("Real-time push instead of polling",
         "Studies comparing real-time push (WebSocket style) with repeated HTTP polling report lower "
         "latency, less data usage and better battery life."),
        ("The gap we found",
         "Most systems are either hardware-only with a basic SMS display, or app-only with no "
         "institutional access control. Few combine a low-cost node with a role-based web dashboard."),
    ]
    for head, body in lit_items:
        para(ltf, head, 11.5, True, NAVY, before=11)
        para(ltf, body, 9.8, False, DARK, before=2, spacing=1.28)

    para(ltf, "Read as background study only - our main design input was the field survey on the right.",
         8.8, False, MUTED, before=13, italic=True)

    design = rect(s, 1.03, 5.6, 4.99, 0.85, fill=TINT, line=RGBColor(0xC7, 0xD2, 0xFE), pad=0.14)
    dtf = design.text_frame
    para(dtf, "Design decision taken from this: a GPS + 4G node that pushes every update, instead of "
              "an app that keeps asking a server.", 9, True, NAVY, first=True, spacing=1.2)

    card(s, 6.55, 1.5, 6.033, 5.25, pad=0.0)

    t1 = textbox(s, 6.79, 1.72, 5.55, 0.3)
    para(t1.text_frame, "B.  FIELD SURVEY AT KLEIT (PRIMARY DATA)", 9.5, True, AMBER, first=True)

    t2 = textbox(s, 6.79, 2.05, 5.55, 0.28)
    para(t2.text_frame, "Students (day-scholars, informal interviews)", 10.5, True, NAVY, first=True)

    t3 = textbox(s, 6.79, 2.34, 5.55, 0.8)
    ttf3 = t3.text_frame
    para(ttf3, "•  Missed the bus because it left a minute or two early.", 9.3, False, DARK, first=True)
    para(ttf3, "•  Waited 20-30 minutes without knowing where the bus was.", 9.3, False, DARK, before=3)
    para(ttf3, "•  Boarded a full bus without knowing another bus was behind.", 9.3, False, DARK, before=3)

    t4 = textbox(s, 6.79, 3.16, 5.55, 0.28)
    para(t4.text_frame, "Drivers interviewed: 5 (one for every college bus)", 10.5, True, NAVY, first=True)

    tbl = add_table(s, 6.79, 3.5, [1.62, 2.62, 0.85], [0.3] + [0.32] * 5)
    rows = [
        ("Bus", "Route", "Stops"),
        ("Malaprabha", "KLE - BVB", "10"),
        ("Shalmala", "KLE - Dharwad", "8"),
        ("Markandeyya", "KLE - Goppankoppa", "12"),
        ("Bheema", "KLE - Madhura Colony", "8"),
        ("Mahadayyi", "KLE - Endipump", "8"),
    ]
    for r, row in enumerate(rows):
        for c, text in enumerate(row):
            head = r == 0
            fill_cell(
                tbl.cell(r, c), text,
                NAVY if head else (TINT if r % 2 == 0 else CARD),
                color=CARD if head else DARK,
                size=9 if head else 8.8,
                bold=head or c == 0,
                align=PP_ALIGN.CENTER if c == 2 else PP_ALIGN.LEFT,
            )

    t5 = textbox(s, 6.79, 5.45, 5.55, 0.3)
    para(t5.text_frame, "Drivers also gave their exact stopping points, which we used as map markers.",
         8.8, False, MUTED, first=True, italic=True)

    take = rect(s, 6.79, 5.75, 5.55, 0.72, fill=TINT,
                line=RGBColor(0xC7, 0xD2, 0xFE), pad=0.14)
    ttf6 = take.text_frame
    para(ttf6, "Takeaway: students do not need one more phone number - they need the bus position "
               "and an ETA for their own stop.", 9.3, True, NAVY, first=True, spacing=1.2)

    notes(s, "We did not do a large literature survey. We read the general class of papers on "
             "GPS-GSM vehicle tracking to confirm the standard architecture - GPS plus a GSM or 4G "
             "module plus a microcontroller - and that real-time push beats polling. The important "
             "input was our own survey: we spoke to day-scholars and to five bus drivers, one for "
             "each bus, and collected their route and stop details, which are already in the app.")

    # ========================================================================
    # 5 - OBJECTIVES
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Objectives", "What the system must achieve", 5)

    objectives = [
        ("Live location for every bus",
         "Show all five college buses on a map, refreshed every few seconds, so a student knows "
         "where the bus is before leaving home.", SKY),
        ("Never miss the bus",
         "Give a clear status (moving / stopped / at parking) and a rough ETA for the student's own "
         "stop instead of a phone call.", GREEN),
        ("Low-cost hardware",
         "Build the on-bus tracker from ESP32 + Neo-M8N GPS + A7670C 4G module within Rs. 5,093, "
         "instead of buying a commercial fleet tracker.", AMBER),
        ("Two sources, no downtime",
         "Hardware node as the primary transmitter and the driver's phone as a zero-cost backup, so "
         "tracking never stops.", ROYAL),
        ("Institutional security",
         "Allow only @kleit.ac.in accounts, and let Firestore rules permit writes only from drivers "
         "and admins.", RED),
        ("Fleet view for the office",
         "Give the transport admin one dashboard listing all buses, their routes and whether each "
         "bus is active.", NAVY),
    ]

    cw, ch = 5.75, 1.52
    for i, (title, body, col) in enumerate(objectives):
        x = 0.75 + (i % 2) * (cw + 0.333)
        y = 1.5 + (i // 2) * (ch + 0.17)
        card(s, x, y, cw, ch, pad=0.0)

        badge = rect(s, x + 0.24, y + 0.24, 0.38, 0.38, fill=col, radius=0.2, pad=0.0)
        btf = badge.text_frame
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para(btf, str(i + 1), 12, True, CARD, first=True, align=PP_ALIGN.CENTER)

        t = textbox(s, x + 0.76, y + 0.28, cw - 1.0, 0.32)
        para(t.text_frame, title, 12, True, NAVY, first=True)

        b = textbox(s, x + 0.25, y + 0.70, cw - 0.5, ch - 0.8)
        para(b.text_frame, body, 9.3, False, DARK, first=True, spacing=1.28)

    notes(s, "Our objectives: one, live location of every bus. Two, no missed bus - a clear status and "
             "a rough ETA. Three, keep the hardware cheap. Four, two independent sources so tracking "
             "never stops. Five, restrict access to college accounts. Six, give the transport office "
             "a fleet view.")

    # ========================================================================
    # 6 - EXISTING vs PROPOSED
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Existing System vs Proposed System", "How it is done today, and how we do it", 6)

    intro = textbox(s, 0.75, 1.42, 11.83, 0.3)
    para(intro.text_frame,
         "\"Existing system\" = the manual practice followed today, plus the commercial fleet "
         "trackers sold in the market.",
         9.5, False, MUTED, first=True, italic=True)

    rows = [
        ("How the location is known",
         "Phone calls to the driver or to friends; no live data at all.",
         "Live GPS position pushed to the app every ~3 seconds."),
        ("Waiting at the stop",
         "20-30 minutes of blind waiting, in heat or rain.",
         "Student leaves home when the bus is actually near."),
        ("Full buses",
         "Everyone boards the first bus; nobody knows a second bus is behind.",
         "All five buses visible, so a student can choose a trailing bus."),
        ("Cost",
         "Free but unreliable; commercial trackers are priced per vehicle plus a monthly fee.",
         "Rs. 5,093 one-time hardware and a free software tier."),
        ("Access and safety",
         "Anybody can call; the driver answers while driving; no records.",
         "@kleit.ac.in login only, role-based writes, every update timestamped."),
        ("Data for the office",
         "None. No history of trips or delays.",
         "Each bus's position, status and last update time are stored."),
    ]

    tbl = add_table(s, 0.75, 1.78, [2.75, 4.55, 4.533], [0.46] + [0.72] * 6)
    for c, text in enumerate(["Parameter", "Existing system (today)", "Proposed system (ours)"]):
        fill_cell(tbl.cell(0, c), text, NAVY, color=CARD, size=10.5, bold=True, pad=0.14)
    for r, (param, old, new) in enumerate(rows, start=1):
        fill_cell(tbl.cell(r, 0), param, RGBColor(0xF1, 0xF5, 0xF9), color=NAVY, size=9.5,
                  bold=True, pad=0.14)
        fill_cell(tbl.cell(r, 1), old, CARD, color=MUTED, size=9.3, pad=0.14)
        fill_cell(tbl.cell(r, 2), new, TINT, color=DARK, size=9.3, pad=0.14)

    notes(s, "There is no existing system in our college that tracks buses live - today it is only "
             "phone calls. So we compare against two things: the manual practice, and the "
             "commercial trackers available in the market. The table shows the difference in "
             "location knowledge, waiting time, crowding, cost, access control and data.")

    # ========================================================================
    # 7 - BLOCK DIAGRAM
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Block Diagram & Data Flow", "From the bus to the student's screen", 7)

    def block(x, y, w, h, title, detail, accent, fill=CARD, tsize=10.5, dsize=8.6):
        shp = card(s, x, y, w, h, fill=fill, line=accent, lw=1.4, pad=0.16)
        tf = shp.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para(tf, title, tsize, True, NAVY, first=True)
        para(tf, detail, dsize, False, DARK, before=3, spacing=1.22)

    # Band 1 - sources on the bus
    block(0.75, 1.5, 5.69, 1.12,
          "ON-BUS HARDWARE NODE  (primary)",
          "Neo-M8N GPS  >  ESP32  >  A7670C 4G LTE  |  3250 mAh battery via LM2596",
          SKY, fill=TINT)
    block(6.89, 1.5, 5.69, 1.12,
          "DRIVER'S PHONE  (backup transmitter)",
          "navigator.geolocation.watchPosition  |  Start / Stop Trip buttons",
          AMBER, fill=RGBColor(0xFF, 0xFB, 0xEB))

    arrow(s, 3.6, 2.62, 3.6, 3.16)
    arrow(s, 9.74, 2.62, 9.74, 3.16)

    # Band 2 - cloud
    block(0.75, 3.16, 11.83, 1.0,
          "FIREBASE CLOUD  (Google)",
          "Authentication: @kleit.ac.in + role check   |   "
          "Cloud Firestore: buses/{busId} = { lat, lng, active, updatedAt }   |   onSnapshot push",
          ROYAL, fill=CARD, tsize=10.5, dsize=8.8)

    for cx in (2.8, 6.665, 10.53):
        arrow(s, cx, 4.16, cx, 4.70)

    # Band 3 - user apps
    bw = 3.644
    block(0.75, 4.70, bw, 1.02,
          "STUDENT DASHBOARD",
          "React 19 + Leaflet map, 5-bus list, status card, rough ETA",
          GREEN, fill=RGBColor(0xEC, 0xFD, 0xF5), tsize=10, dsize=8.4)
    block(4.844, 4.70, bw, 1.02,
          "DRIVER APP",
          "Start / Stop trip, GPS permission and error messages",
          GREEN, fill=RGBColor(0xEC, 0xFD, 0xF5), tsize=10, dsize=8.4)
    block(8.938, 4.70, bw, 1.02,
          "ADMIN DASHBOARD",
          "All five buses on one map, routes, active status (Phase 3)",
          GREEN, fill=RGBColor(0xEC, 0xFD, 0xF5), tsize=10, dsize=8.4)

    cap = textbox(s, 0.75, 5.85, 11.83, 0.24)
    para(cap.text_frame,
         "Workflow:   read path = onSnapshot push to every open app   |   "
         "write path = drivers and admins only (Firestore security rules)",
         8.8, True, ROYAL, first=True)

    steps = [
        "1  Driver taps Start Trip",
        "2  Phone GPS sends a fix",
        "3  Write lat/lng every 3 s",
        "4  Firestore pushes to students",
        "5  Marker moves, ETA updates",
    ]
    chip_w, chip_gap = 2.29, 0.108
    for i, text in enumerate(steps):
        x = 0.75 + i * (chip_w + chip_gap)
        shp = rect(s, x, 6.16, chip_w, 0.6, fill=CARD, line=BORDER, pad=0.08)
        tf = shp.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para(tf, text, 8.4, True, NAVY, first=True, align=PP_ALIGN.CENTER, spacing=1.1)

    notes(s, "This is the block diagram. On the bus side there are two sources: our hardware node - "
             "the Neo-M8N GPS feeds the ESP32, which sends the position through the A7670C 4G "
             "module - and the driver's phone as a backup. Both write to Firebase, where "
             "Authentication checks the college domain and the role, and Cloud Firestore stores "
             "each bus as a document. Firestore then pushes the change to every open app, so the "
             "student's marker moves without refreshing. When the driver taps Stop Trip, active "
             "becomes false and the marker returns to the parking spot.")

    # ========================================================================
    # 8 - HARDWARE / SOFTWARE
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Hardware & Software Requirements", "Components, cost and the software stack", 8)

    hlabel = textbox(s, 0.75, 1.44, 5.9, 0.28)
    para(hlabel.text_frame, "A.  HARDWARE COMPONENTS AND COST", 9.5, True, SKY, first=True)

    hw_rows = [
        ("Component", "Cost"),
        ("GSM module - A7670C (4G LTE)", "Rs. 1,860"),
        ("GPS module - Neo-M8N", "Rs. 870"),
        ("ESP32 development board", "Rs. 400"),
        ("Li-ion battery 3250 mAh, 50C", "Rs. 1,625"),
        ("LM2596 buck converter (x2)", "Rs. 124"),
        ("Caps + diode (104, 1000 uF, 1N4007)", "Rs. 14"),
        ("Online delivery charges", "Rs. 200"),
        ("TOTAL", "Rs. 5,093"),
    ]
    heights = [0.4] + [0.37] * 7 + [0.44]
    tbl = add_table(s, 0.75, 1.78, [4.32, 1.58], heights)
    for r, (name, cost) in enumerate(hw_rows):
        head, total = r == 0, r == len(hw_rows) - 1
        fill = NAVY if head else (TINT if total else CARD)
        color = CARD if head else (NAVY if total else DARK)
        fill_cell(tbl.cell(r, 0), name, fill, color=color, size=9.2, bold=head or total)
        fill_cell(tbl.cell(r, 1), cost, fill, color=color, size=9.2, bold=head or total,
                  align=PP_ALIGN.RIGHT)

    note = textbox(s, 0.75, 5.42, 5.9, 0.5)
    ntf = note.text_frame
    para(ntf, "Shared equally by the team: Rs. 848.83 per member.", 8.8, True, NAVY, first=True)
    para(ntf, "Still to buy / finish: header pins, connecting wires, PCB, soldering, enclosure.",
         8.8, False, AMBER, before=3)

    why = rect(s, 0.75, 5.95, 5.9, 0.78, fill=RGBColor(0xF1, 0xF5, 0xF9), line=BORDER, pad=0.14)
    wtf = why.text_frame
    para(wtf, "Why these parts: 4G because 2G/3G is being phased out, Neo-M8N for metre-level "
              "accuracy, and LM2596 buck converters to step the battery down to safe levels.",
         8.5, False, DARK, first=True, spacing=1.18)

    slabel = textbox(s, 6.95, 1.44, 5.63, 0.28)
    para(slabel.text_frame, "B.  SOFTWARE STACK", 9.5, True, SKY, first=True)

    sw = card(s, 6.95, 1.78, 5.633, 4.95, pad=0.26)
    stf = sw.text_frame
    para(stf, "Mobile-first web app + serverless cloud", 9.8, True, MUTED, first=True)
    stack = [
        ("React 19 + Vite (JSX)", "component-based UI, instant reload while coding"),
        ("Tailwind CSS v4", "mobile-first responsive styling"),
        ("Leaflet + react-leaflet", "map with OpenStreetMap tiles, no API key"),
        ("Firebase Authentication", "email/password, @kleit.ac.in only"),
        ("Cloud Firestore", "real-time database, onSnapshot listener"),
        ("Firebase Hosting (Phase 4)", "free HTTPS hosting, needed for phone testing"),
        ("ESP32 firmware (C++, planned)", "TinyGPS++ NMEA parsing + AT commands"),
        ("Git + GitHub", "version control for the team"),
    ]
    for name, detail in stack:
        para(stf, name, 10.2, True, NAVY, before=10)
        para(stf, detail, 8.8, False, DARK, before=1)

    tail = rect(s, 7.15, 6.13, 5.233, 0.42, fill=TINT, line=None, pad=0.0)
    ttf = tail.text_frame
    ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(ttf, "No paid map API  •  no server to maintain  •  free Firebase tier",
         8.6, True, GREEN, first=True, align=PP_ALIGN.CENTER)

    notes(s, "Hardware: the A7670C 4G module, the Neo-M8N GPS, the ESP32 board, a 3250 mAh "
             "battery, two buck converters and small passives, plus delivery - five thousand and "
             "ninety-three rupees in total, shared equally. We still have to buy header pins, wires "
             "and a PCB and finish the soldering. Software: React 19 with Vite, Tailwind v4, Leaflet "
             "with OpenStreetMap, Firebase Auth and Firestore, plus Git. Nothing needs a paid "
             "licence.")

    # ========================================================================
    # 9 - METHODOLOGY & PRELIMINARY WORK
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Methodology & Preliminary Work", "How we are building it, and what already runs", 9)

    phases = [
        ("Phase 1  -  Frontend & live map", "DONE", GREEN,
         "React 19 + Tailwind v4 scaffold; Leaflet + OpenStreetMap map; verified campus and "
         "parking coordinates; mobile-first layout."),
        ("Phase 2  -  Cloud & real-time data", "DONE", GREEN,
         "Firebase Auth (@kleit.ac.in only) and role routing; driver GPS broadcaster; student live "
         "map; Firestore security rules."),
        ("Phase 3  -  Admin dashboard & hardware", "IN PROGRESS", AMBER,
         "Dashboard for all five buses; assembling the node on PCB - header pins, wires, soldering, "
         "battery pack, enclosure."),
        ("Phase 4  -  ETA, alerts & deployment", "NEXT", ROYAL,
         "ETA from measured GPS speed instead of a fixed 25 km/h; arrival notification; final UI "
         "polish; Firebase Hosting."),
    ]

    for i, (title, status, col, detail) in enumerate(phases):
        y = 1.5 + i * 1.19
        card(s, 0.75, y, 7.35, 1.07, pad=0.0)
        rect(s, 0.75, y + 0.14, 0.075, 0.79, fill=col, shape=MSO_SHAPE.RECTANGLE)

        t = textbox(s, 1.0, y + 0.12, 5.35, 0.28)
        para(t.text_frame, title, 11, True, NAVY, first=True)

        pill = rect(s, 6.55, y + 0.13, 1.35, 0.26, fill=col, pad=0.0)
        ptf = pill.text_frame
        ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para(ptf, status, 7.5, True, CARD, first=True, align=PP_ALIGN.CENTER)

        d = textbox(s, 1.0, y + 0.45, 5.35, 0.55)
        para(d.text_frame, detail, 8.6, False, DARK, first=True, spacing=1.2)

    pic = s.shapes.add_picture(
        os.path.join("presentation_assets", "student_dashboard.png"),
        Inches(8.5), Inches(1.5), width=Inches(4.08),
    )
    pic.line.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)
    pic.line.width = Pt(1.25)

    cap = textbox(s, 8.5, 3.56, 4.08, 0.5)
    para(cap.text_frame, "Working prototype: student dashboard with the live bus, the five-bus list "
                         "and the status card.", 8.4, False, MUTED, first=True, spacing=1.15)

    work = textbox(s, 8.5, 4.2, 4.08, 1.3)
    wtf = work.text_frame
    para(wtf, "ALREADY WORKING", 9, True, GREEN, first=True)
    for item in [
        "Sign-in restricted to @kleit.ac.in",
        "Driver phone streams GPS to Firestore",
        "Student map updates without refreshing",
        "Five buses with their real routes and stops",
    ]:
        para(wtf, "•  " + item, 8.8, False, DARK, before=5, spacing=1.15)

    nbox = rect(s, 8.5, 5.78, 4.08, 0.88, fill=TINT, line=RGBColor(0xC7, 0xD2, 0xFE), pad=0.16)
    ntf = nbox.text_frame
    para(ntf, "In this demo: the driver taps Start Trip and the marker moves live on the student's "
              "screen.", 8.8, True, NAVY, first=True, spacing=1.2)

    notes(s, "Our method is a four-phase build. Phase 1 and Phase 2 are finished and tested - the "
             "map, the login, the driver broadcast and the live student view. This screenshot is the "
             "app running right now. Phase 3, which we are doing now, is the admin dashboard and the "
             "hardware assembly. Phase 4 is the real ETA, notifications and hosting.")

    # ========================================================================
    # 10 - EXPECTED RESULTS
    # ========================================================================
    s = prs.slides.add_slide(blank)
    page(s, "Expected Results & Future Scope", "What the demo should prove", 10)

    results = [
        ("Live location, no phone calls",
         "The bus marker moves on the student's map every few seconds, with a clear status card "
         "and a rough ETA to campus.", SKY),
        ("Fewer missed buses, less waiting",
         "A student can leave home at the right time, and can see all five buses instead of forcing "
         "into the first one.", GREEN),
        ("A usable record for the office",
         "Every bus reports position, status and last update time, so delays can actually be "
         "measured.", AMBER),
    ]

    cw, gap = 3.711, 0.35
    for i, (title, body, col) in enumerate(results):
        x = 0.75 + i * (cw + gap)
        card(s, x, 1.5, cw, 1.62, pad=0.24)
        rect(s, x, 1.5, cw, 0.07, fill=col, shape=MSO_SHAPE.RECTANGLE)
        t = textbox(s, x + 0.24, 1.74, cw - 0.48, 1.25)
        tf = t.text_frame
        para(tf, title, 11.5, True, NAVY, first=True)
        para(tf, body, 9.2, False, DARK, before=5, spacing=1.3)

    future = card(s, 0.75, 3.3, 11.833, 1.1, fill=TINT,
                  line=RGBColor(0xC7, 0xD2, 0xFE), pad=0.26)
    ftf = future.text_frame
    para(ftf, "FUTURE SCOPE", 9, True, ROYAL, first=True)
    para(ftf,
         "ETA from measured GPS speed  •  push notification when the bus is 1 km away  •  "
         "stop-wise arrival alerts  •  permanent on-bus enclosure  •  Firebase Hosting deployment",
         10, False, DARK, before=5, spacing=1.25)

    label = textbox(s, 0.75, 4.56, 11.83, 0.24)
    para(label.text_frame, "HOW WE WILL JUDGE SUCCESS", 9, True, SKY, first=True)

    checks = [
        ("under 5 s", "marker update after a GPS fix"),
        ("1 tap", "to find your bus on the map"),
        ("any phone", "works in the browser over 4G"),
        ("0", "logins from outside the college"),
    ]
    chip_w = (11.833 - 3 * 0.14) / 4
    for i, (value, text) in enumerate(checks):
        x = 0.75 + i * (chip_w + 0.14)
        shp = rect(s, x, 4.82, chip_w, 0.7, fill=CARD, line=BORDER, pad=0.14)
        tf = shp.text_frame
        para(tf, value, 13, True, NAVY, first=True)
        para(tf, text, 8.2, False, MUTED, before=1, spacing=1.1)

    thanks = rect(s, 0.75, 5.72, 11.833, 1.0, fill=NAVY, line=NAVY, pad=0.0)
    ttf = thanks.text_frame
    ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(ttf, "THANK YOU", 16, True, CARD, first=True, align=PP_ALIGN.CENTER)
    para(ttf, "Questions are welcome  •  Guide: Mrs. Hema Soujanya", 9.5, False,
         RGBColor(0xBF, 0xDB, 0xFE), before=3, align=PP_ALIGN.CENTER)

    notes(s, "To conclude: the student sees the live bus instead of calling anybody; waiting and "
             "missed buses go down because all five buses are visible; and the transport office "
             "finally gets data. We will judge success on a five-second update, one tap to find the "
             "bus, working on any phone browser, and zero logins from outside the college. Thank "
             "you - we are ready for the live demo.")

    out = os.path.abspath(
        os.environ.get("DECK_OUT", "College_Bus_Tracking_System_Demo_FINAL.pptx")
    )
    # Add the same transition to every slide (covers 1->2, 2->3, ... 9->10).
    for sl in prs.slides:
        add_transition(sl, TRANSITION_STYLE, TRANSITION_SPEED)

    prs.core_properties.title = "College Bus Tracking System using a Live Dashboard"
    prs.core_properties.author = ("Aditya N Shadaguppi, Ayan Ainaf, "
                                  "Mahesh B Achagond, Manikant T Gabbur")
    prs.save(out)
    print("Saved:", out)
    print("Slides:", len(prs.slides._sldIdLst))


if __name__ == "__main__":
    build()
