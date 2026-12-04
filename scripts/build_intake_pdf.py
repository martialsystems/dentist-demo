#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Builds forms/new-patient-intake-form.pdf: a fillable AcroForm, Letter, 3 pages.

Needs reportlab and pypdf (pip install reportlab pypdf). No other tools.
    python3 scripts/build_intake_pdf.py
Questions come from scripts/intake_spec.py, shared with the online demo form.
"""
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject, TextStringObject
from reportlab.lib.colors import Color, HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import intake_spec as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "forms" / "new-patient-intake-form.pdf"

W, H = 612, 792
M = 40
CW = W - 2 * M

ACCENT = HexColor("#0f5f63")
ACCENT_D = HexColor("#0a4447")
GOLD = HexColor("#f2b84b")
KICKER = HexColor("#a3462c")
INK = HexColor("#111d29")
MUTED = HexColor("#4a5866")
LINE = HexColor("#e2ddd2")
PANEL = HexColor("#f5f3ee")
TINT = HexColor("#e6f2f1")
FIELD_FILL = HexColor("#f7f9fb")
FIELD_LINE = HexColor("#6c7c8c")

PAGES = 3
tab_log = []  # (page, name) in creation order, to check tab order


class Form:
    def __init__(self, path):
        self.c = canvas.Canvas(str(path), pagesize=(W, H), pageCompression=1)
        self.c.setTitle("Sorrel Bridge Family Dental: New patient intake form")
        self.c.setAuthor("Sorrel Bridge Family Dental (fictional demo practice)")
        self.c.setSubject("Fillable new-patient intake form. Demo form, not a real practice.")
        self.c.setCreator("Sorrel Bridge Family Dental demo")
        self.c.setKeywords("intake form, new patient, dental, dentistry, demo")
        self.page = 0
        self.f = self.c.acroForm

    # ---- drawing helpers ----
    def text(self, x, y, s, font="Helvetica", size=9, color=INK, align="left"):
        c = self.c
        c.setFillColor(color)
        c.setFont(font, size)
        if align == "right":
            c.drawRightString(x, y, s)
        elif align == "center":
            c.drawCentredString(x, y, s)
        else:
            c.drawString(x, y, s)

    def para(self, x, y, s, width, font="Helvetica", size=9, color=MUTED, lead=12.5):
        lines = simpleSplit(s, font, size, width)
        for ln in lines:
            self.text(x, y, ln, font, size, color)
            y -= lead
        return y

    def logo(self, x, y_bottom, size):
        c = self.c
        c.saveState()
        c.translate(x, y_bottom + size)
        k = size / 48.0
        c.scale(k, -k)
        c.setFillColor(ACCENT)
        c.roundRect(0, 0, 48, 48, 12, stroke=0, fill=1)
        # Tooth mark, same path as favicon.svg (y grows down because of the flip above)
        p = c.beginPath()
        p.moveTo(17, 10)
        p.curveTo(12.2, 10, 9.5, 13.6, 9.5, 18.6)
        p.curveTo(9.5, 23, 11.3, 25.8, 12.3, 30)
        p.curveTo(13.3, 34, 13.8, 39, 17, 39)
        p.curveTo(19.8, 39, 20.3, 34.4, 21.3, 31.2)
        p.curveTo(21.9, 29.3, 22.6, 28.4, 24, 28.4)
        p.curveTo(25.4, 28.4, 26.1, 29.3, 26.7, 31.2)
        p.curveTo(27.7, 34.4, 28.2, 39, 31, 39)
        p.curveTo(34.2, 39, 34.7, 34, 35.7, 30)
        p.curveTo(36.7, 25.8, 38.5, 23, 38.5, 18.6)
        p.curveTo(38.5, 13.6, 35.8, 10, 31, 10)
        p.curveTo(28.2, 10, 26.6, 11.6, 24, 11.6)
        p.curveTo(21.4, 11.6, 19.8, 10, 17, 10)
        p.close()
        c.setFillColor(white)
        c.drawPath(p, stroke=0, fill=1)
        c.setFillColor(GOLD)
        s = c.beginPath()  # four-point sparkle in the top-right corner
        for i, (px, py) in enumerate([(40.5, 4.5), (41.7, 7.3), (44.5, 8.5), (41.7, 9.7), (40.5, 12.5), (39.3, 9.7), (36.5, 8.5), (39.3, 7.3)]):
            (s.moveTo if i == 0 else s.lineTo)(px, py)
        s.close()
        c.drawPath(s, stroke=0, fill=1)
        c.restoreState()

    def start_page(self, n):
        self.page = n
        c = self.c
        if n == 1:
            c.setFillColor(ACCENT)
            c.rect(0, H - 92, W, 92, stroke=0, fill=1)
            c.setFillColor(GOLD)
            c.rect(0, H - 95, W, 3, stroke=0, fill=1)
            self.logo(M, H - 70, 44)
            self.text(M + 56, H - 46, "Sorrel Bridge Family Dental", "Helvetica-Bold", 17, white)
            self.text(M + 56, H - 62, "CLEANINGS  \u00b7  FAMILY DENTISTRY  \u00b7  EMERGENCY CARE", "Helvetica", 7.5, HexColor("#cdeae7"))
            self.text(W - M, H - 46, "New patient intake form", "Helvetica-Bold", 14, white, "right")
            self.text(W - M, H - 62, "Please complete before your first visit", "Helvetica", 8.5, HexColor("#cdeae7"), "right")
            return H - 118
        self.logo(M, H - 54, 24)
        self.text(M + 32, H - 42, "Sorrel Bridge Family Dental", "Helvetica-Bold", 11, ACCENT_D)
        self.text(W - M, H - 42, f"New patient intake form  \u00b7  page {n} of {PAGES}", "Helvetica", 8.5, MUTED, "right")
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.6)
        c.line(M, H - 62, W - M, H - 62)
        return H - 86

    def footer(self):
        c = self.c
        c.setStrokeColor(LINE)
        c.setLineWidth(0.7)
        c.line(M, 46, W - M, 46)
        self.text(M, 33, "Sorrel Bridge Family Dental  \u00b7  240 Millrace Road, Sorrel Bridge, IN 46000  \u00b7  (463) 555-0172", "Helvetica", 7.5, MUTED)
        self.text(W - M, 33, f"Page {self.page} of {PAGES}", "Helvetica-Bold", 7.5, ACCENT_D, "right")
        self.text(M, 23, "Fictional demo practice. This form does not ask for a Social Security number.", "Helvetica", 7, MUTED)
        self.text(W - M, 23, "Demo form by Martial Web Studios", "Helvetica", 7, MUTED, "right")

    def section(self, y, num, title, note=None):
        c = self.c
        c.setFillColor(ACCENT)
        c.roundRect(M, y - 16, 18, 18, 5, stroke=0, fill=1)
        self.text(M + 9, y - 10.5, str(num), "Helvetica-Bold", 10, white, "center")
        self.text(M + 26, y - 11, title, "Helvetica-Bold", 12.5, ACCENT_D)
        if note:
            self.text(W - M, y - 10.5, note, "Helvetica", 8, MUTED, "right")
        c.setStrokeColor(LINE)
        c.setLineWidth(0.8)
        c.line(M, y - 22, W - M, y - 22)
        return y - 34

    # ---- fields ----
    def tf(self, name, x, y, w, label, h=18, tip=None, multiline=False):
        """Label above, field below. y is the top of the label. Returns bottom y of the field."""
        self.text(x, y - 7, label.upper(), "Helvetica-Bold", 6.6, MUTED)
        top = y - 10
        self.f.textfield(
            name=name, tooltip=tip or label, x=x, y=top - h, width=w, height=h,
            borderStyle="solid", borderColor=FIELD_LINE, fillColor=FIELD_FILL, textColor=INK,
            borderWidth=0.75, forceBorder=True, fontName="Helvetica", fontSize=10,
            fieldFlags="multiline" if multiline else "",
        )
        tab_log.append((self.page, name))
        return top - h

    def cb(self, name, x, y, label, tip=None, size=10, label_w=None):
        """Checkbox with its label to the right. y is the top of the box."""
        self.f.checkbox(
            name=name, tooltip=tip or label, x=x, y=y - size, size=size, buttonStyle="check",
            borderColor=FIELD_LINE, fillColor=FIELD_FILL, textColor=ACCENT_D, forceBorder=True, borderWidth=0.75,
            checked=False,
        )
        tab_log.append((self.page, name))
        self.text(x + size + 5, y - size + 2.2, label, "Helvetica", 8.8, INK)

    def cb_grid(self, items, y, cols, pitch=17.5, x0=M, width=CW):
        colw = width / cols
        rows = (len(items) + cols - 1) // cols
        for i, (name, label) in enumerate(items):  # row-major, so tab order reads left to right
            r, k = divmod(i, cols)
            self.cb(name, x0 + k * colw, y - r * pitch, label)
        return y - rows * pitch

    def radio_group(self, name, values, xs, y, tip, size=10):
        for v, x in zip(values, xs):
            self.f.radio(
                name=name, tooltip=tip, value=v, selected=False, x=x, y=y - size, size=size,
                buttonStyle="circle", shape="circle", borderColor=FIELD_LINE, fillColor=FIELD_FILL,
                textColor=ACCENT_D, forceBorder=True, borderWidth=0.75,
            )
        tab_log.append((self.page, name))

    def end_page(self):
        self.footer()
        self.c.showPage()


def build(path):
    F = Form(path)
    half = (CW - 14) / 2
    third = (CW - 28) / 3
    sub = (half - 14) / 2
    x2 = M + half + 14

    # ---------------- Page 1 ----------------
    y = F.start_page(1)
    y = F.para(M, y + 8, "Fill this out on your computer, tablet, or phone, or print it and use a pen. "
               "Skip anything you are not sure about and we will go over it together. "
               "Answers stay private to your care team.", CW, size=9.2, color=MUTED) - 6

    y = F.section(y, 1, "Patient information")
    b = F.tf("patient_name", M, y, half, "Patient full name")
    F.tf("patient_dob", x2, y, sub, "Date of birth (MM/DD/YYYY)")
    F.tf("patient_phone", x2 + sub + 14, y, sub, "Mobile phone")
    y = b - 9
    b = F.tf("guardian_name", M, y, half, "Parent or guardian (if patient is under 18)")
    F.tf("patient_email", x2, y, half, "Email")
    y = b - 9
    b = F.tf("address_street", M, y, half, "Street address")
    cw_ = half - 52 - 62 - 20
    F.tf("address_city", x2, y, cw_, "City")
    F.tf("address_state", x2 + cw_ + 10, y, 52, "State")
    F.tf("address_zip", x2 + cw_ + 10 + 52 + 10, y, 62, "ZIP")
    y = b - 10
    F.text(M, y - 7, "REMINDERS", "Helvetica-Bold", 6.6, MUTED)
    F.cb("consent_text", M + 62, y, "OK to text me appointment reminders")
    F.cb("consent_email", M + 62 + 190, y, "OK to email me reminders and receipts")
    y -= 24
    b = F.tf("emergency_name", M, y, half, "Emergency contact name")
    F.tf("emergency_relation", x2, y, sub, "Relationship")
    F.tf("emergency_phone", x2 + sub + 14, y, sub, "Phone")
    y = b - 18

    y = F.section(y, 2, "Insurance", "Bring your insurance cards to your visit")
    F.text(M, y - 6, "PRIMARY DENTAL INSURANCE", "Helvetica-Bold", 7.4, ACCENT)
    F.cb("no_insurance", W - M - 214, y + 3, "No dental insurance. I will pay at my visit")
    y -= 14
    b = F.tf("den_carrier", M, y, half, "Carrier")
    F.tf("den_member_id", x2, y, half, "Member ID")
    y = b - 9
    b = F.tf("den_insured_name", M, y, half, "Insured person's name")
    F.tf("den_insured_dob", x2, y, half, "Insured person's date of birth")
    y = b - 12
    F.text(M, y - 6, "SECONDARY DENTAL INSURANCE (IF ANY)", "Helvetica-Bold", 7.4, ACCENT)
    y -= 14
    b = F.tf("den2_carrier", M, y, half, "Carrier")
    F.tf("den2_member_id", x2, y, half, "Member ID")
    y = b - 9
    b = F.tf("den2_insured_name", M, y, half, "Insured person's name")
    F.tf("den2_insured_dob", x2, y, half, "Insured person's date of birth")
    y = b - 18

    y = F.section(y, 3, "Your visit")
    b = F.tf("visit_reason", M, y, CW, "What brings you in? Tell us in your own words", h=40, multiline=True)
    y = b - 9
    b = F.tf("last_visit", M, y, half, "When was your last dental visit? (month and year)")
    F.tf("heard_about", x2, y, half, "How did you hear about us?")
    F.end_page()

    # ---------------- Page 2 ----------------
    y = F.start_page(2)
    y = F.section(y, 4, "Health history")
    F.text(M, y - 6, "I CURRENTLY HAVE", "Helvetica-Bold", 7.4, ACCENT)
    F.cb("have_denture", M + 110, y + 3, "Dentures or a partial")
    F.cb("have_ortho", M + 240, y + 3, "Braces, aligners, or retainer")
    F.cb("have_guard", M + 410, y + 3, "Night guard")
    y -= 21
    b = F.tf("previous_dentist", M, y, half, "Previous dentist (name and city)")
    F.tf("last_xrays", x2, y, half, "Date of your last dental X-rays, if you know")
    y = b - 9
    b = F.tf("physician", M, y, CW, "Your physician (name and phone), if you have one", h=24)
    y = b - 9
    b = F.tf("medications", M, y, CW, "Medicines and supplements you take, including blood thinners and bone medicines", h=40, multiline=True)
    y = b - 12
    F.text(M, y - 6, "TOBACCO", "Helvetica-Bold", 7.4, ACCENT)
    xs = [M + 62, M + 62 + 82, M + 62 + 82 + 92]
    F.radio_group("tobacco", ["never", "former", "current"], xs, y + 3, "Tobacco use")
    for xx, lab in zip(xs, ["Never", "Former", "Current"]):
        F.text(xx + 15, y - 5.8, lab, "Helvetica", 8.8, INK)
    y -= 24
    F.text(M, y - 6, "DO YOU HAVE, OR HAVE YOU HAD, ANY OF THESE?", "Helvetica-Bold", 7.4, ACCENT)
    y -= 15
    y = F.cb_grid(S.CONDITIONS, y, 3)
    y -= 5
    b = F.tf("conditions_other", M, y, CW, "Anything else we should know about your health")
    y = b - 20

    y = F.section(y, 5, "Dental history")
    F.text(M, y - 6, "ANY OF THESE RIGHT NOW?", "Helvetica-Bold", 7.4, ACCENT)
    y -= 15
    y = F.cb_grid(S.SYMPTOMS, y, 3)
    y -= 9
    F.text(M, y - 6, "HAVE YOU HAD ANY OF THESE?", "Helvetica-Bold", 7.4, ACCENT)
    y -= 15
    y = F.cb_grid(S.DIAGNOSES, y, 3)
    y -= 5
    b = F.tf("dental_history_other", M, y, CW, "Other dental problems, injuries, or treatment (with approximate year)")
    F.end_page()

    # ---------------- Page 3 ----------------
    y = F.start_page(3)
    y = F.section(y, 6, "Allergies", "Check all that apply")
    F.text(M, y - 7, "Are you allergic to, or have you had a bad reaction to, any of these?", "Helvetica", 8.8, MUTED)
    y -= 20
    y = F.cb_grid(S.ALLERGIES, y, 3)
    y -= 5
    b = F.tf("allergies_other", M, y, CW, "Other allergies, and what happened")
    y = b - 22

    y = F.section(y, 7, "Your mouth day to day", "Past month")
    F.text(M, y - 7, "How often do you notice each of these? Choose one for each line, from 1 (never) to 5 (always).", "Helvetica", 8.8, MUTED)
    y -= 22
    colx = [M + 318 + i * 42 for i in range(5)]
    for xx, num, lab in zip(colx, "12345", S.SCALE_LABELS):
        F.text(xx + 5, y - 8, num, "Helvetica-Bold", 10, ACCENT_D, "center")
        F.text(xx + 5, y - 17, lab, "Helvetica", 6.6, MUTED, "center")
    y -= 24
    for i, (key, lab) in enumerate(S.COMFORT):
        if i % 2 == 0:
            F.c.setFillColor(PANEL)
            F.c.roundRect(M, y - 20, CW, 24, 6, stroke=0, fill=1)
        F.text(M + 10, y - 12.5, lab, "Helvetica", 9.3, INK)
        F.radio_group(key, list("12345"), colx, y - 3, f"{lab}. 1 is never, 5 is always")
        y -= 24
    y -= 22

    y = F.section(y, 8, "Signature")
    y = F.para(M, y, "The answers on this form are true and complete to the best of my knowledge. I will tell the "
               "office if my health, medicines, or insurance change. I understand the office's Notice of Privacy Practices "
               "is available at the front desk and on its website.", CW, size=9.2, color=INK, lead=13) - 6
    b = F.tf("signature", M, y, CW - 150 - 14, "Signature of patient, or parent or guardian (type your name, or sign after printing)", h=32)
    F.tf("signature_date", M + CW - 150, y, 150, "Date (MM/DD/YYYY)", h=32)
    y = b - 9
    F.tf("signer_printed", M, y, CW - 150 - 14, "Printed name")
    F.tf("signer_relation", M + CW - 150, y, 150, "Relationship to patient")
    F.end_page()
    F.c.save()


def circle_path(cx, cy, r):
    k = 0.5522847498 * r
    return (f"{cx + r:.3f} {cy:.3f} m "
            f"{cx + r:.3f} {cy + k:.3f} {cx + k:.3f} {cy + r:.3f} {cx:.3f} {cy + r:.3f} c "
            f"{cx - k:.3f} {cy + r:.3f} {cx - r:.3f} {cy + k:.3f} {cx - r:.3f} {cy:.3f} c "
            f"{cx - r:.3f} {cy - k:.3f} {cx - k:.3f} {cy - r:.3f} {cx:.3f} {cy - r:.3f} c "
            f"{cx + k:.3f} {cy - r:.3f} {cx + r:.3f} {cy - k:.3f} {cx + r:.3f} {cy:.3f} c ")


def radio_stream(on):
    """Round radio button: the library's own circle is a tiny speck, so draw it here."""
    fill = "0.969 0.976 0.984 rg"
    line = "0.424 0.486 0.549 RG 0.75 w"
    out = f"q {fill} {line} {circle_path(5, 5, 4.6)} B Q\n"
    if on:
        out += f"q 0.082 0.220 0.353 rg {circle_path(5, 5, 2.5)} f Q\n"
    return out.encode()


def finish(path):
    """Round radios, tab order by rows, form flags, language, and viewer hints."""
    r = PdfReader(str(path))
    w = PdfWriter(clone_from=r)
    for p in w.pages:
        p[NameObject("/Tabs")] = NameObject("/R")
        for a in p.get("/Annots", []):
            a = a.get_object()
            if a.get("/FT") == "/Btn" and int(a.get("/Ff", 0)) == 2:
                a[NameObject("/Ff")] = NumberObject(0)  # the library marks checkboxes "required"; nothing here is
            par = a.get("/Parent")
            if par is None or par.get_object().get("/FT") != "/Btn" or not (int(par.get_object().get("/Ff", 0)) & 32768):
                continue
            par.get_object()[NameObject("/Ff")] = NumberObject(49152)  # radio, no toggle off; not "required"
            a["/MK"].pop("/CA", None)
            for kind in ("/N", "/D", "/R"):
                for state, ref in a["/AP"][kind].items():
                    ref.get_object().set_data(radio_stream(state != "/Off"))
    w._root_object[NameObject("/Lang")] = TextStringObject("en-US")
    w.add_metadata({"/Title": "Sorrel Bridge Family Dental: New patient intake form",
                    "/Author": "Sorrel Bridge Family Dental (fictional demo practice)"})
    w.page_mode = "/UseNone"
    with open(path, "wb") as fh:
        w.write(fh)


if __name__ == "__main__":
    OUT.parent.mkdir(exist_ok=True)
    build(OUT)
    finish(OUT)
    print("wrote", OUT, OUT.stat().st_size, "bytes")
