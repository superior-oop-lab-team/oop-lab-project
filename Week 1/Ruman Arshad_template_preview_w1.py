"""
PERSON 3 - Template Picker + Paper Preview  AND  CV Template Picker + CV Preview
Run:  streamlit run person3_template_preview.py
Needs only:  pip install streamlit
"""

import streamlit as st

st.set_page_config(page_title="PaperCraft - Templates & Preview", page_icon="📝", layout="wide")

# ---------------- STYLE (light theme) ----------------
st.markdown(
    """
<style>
.stApp { background: #F1F5F9; color: #0F172A; }
header[data-testid="stHeader"] { display: none; }
.block-container { max-width: 1150px; padding-top: 1.5rem; }

.topbar { display:flex; justify-content:space-between; align-items:center; padding:10px 0 18px;
          border-bottom:1px solid #E2E8F0; margin-bottom:24px; }
.logo { font-size:20px; font-weight:700; color:#4338CA; }
.stepinfo { color:#64748B; font-size:14px; }
h3.title { margin:0 0 4px; font-size:20px; color:#0F172A; }
p.sub { margin:0 0 14px; color:#64748B; font-size:14px; }

.tcard { background:#FFFFFF; border:2px solid #E2E8F0; border-radius:14px; padding:14px; text-align:center; }
.tcard.active { border-color:#4338CA; box-shadow:0 0 0 4px #EEF2FF; }
.thumb { height:110px; border-radius:8px; margin-bottom:10px; padding:10px; text-align:left; }
.thumb div { height:6px; border-radius:3px; margin-bottom:6px; }
.tcard h4 { margin:0; font-size:15px; color:#0F172A; }
.tcard p { margin:4px 0 0; font-size:12.5px; color:#64748B; }

.tcard.cv.active { border-color:#0D9488; box-shadow:0 0 0 4px #CCFBF1; }
.cvthumb { height:120px; border-radius:8px; margin-bottom:10px; border:1px solid #E5E7EB; overflow:hidden;
           display:flex; text-align:left; background:#FFFFFF; }

div.stButton > button { border-radius:10px; font-weight:600; }
div.stButton > button[kind="primary"] { background:#4338CA; border:none; }
</style>
""",
    unsafe_allow_html=True,
)

# ---------------- SAMPLE DATA ----------------
PAPER = {
    "school": "Greenfield Public School",
    "title": "Physics Final Term Examination 2026",
    "subject": "Physics",
    "grade": "Grade 9",
    "date": "20 December 2026",
    "duration": "2 hours",
    "total_marks": 20,
    "exam_type": "Final Term",
    "board": "Federal Board (FBISE)",
    "instructions": ["Attempt all questions.", "Write neatly and show all working.",
                     "Use of a calculator is allowed."],
}

SECTIONS = [
    {"name": "Section A: Multiple Choice Questions", "note": "Choose the correct option.", "questions": [
        {"text": "The SI unit of force is:", "marks": 1, "options": ["Joule", "Newton", "Watt", "Pascal"]},
        {"text": "Which quantity is a vector?", "marks": 1, "options": ["Mass", "Speed", "Velocity", "Time"]},
        {"text": "Acceleration due to gravity on Earth is about:", "marks": 1,
         "options": ["9.8 m/s²", "8.9 m/s²", "10.8 m/s²", "6.7 m/s²"]},
        {"text": "Work done is zero when the angle between force and displacement is:", "marks": 1,
         "options": ["0°", "45°", "90°", "180°"]},
    ]},
    {"name": "Section B: True or False", "note": "Write T for true and F for false.", "questions": [
        {"text": "Speed is a scalar quantity.", "marks": 1, "options": []},
        {"text": "Friction always opposes motion.", "marks": 1, "options": []},
        {"text": "Mass of a body changes on the Moon.", "marks": 1, "options": []},
    ]},
    {"name": "Section C: Short Questions", "note": "Answer each question briefly.", "questions": [
        {"text": "State Newton's second law of motion and write its formula.", "marks": 3, "options": []},
        {"text": "Differentiate between distance and displacement with one example each.", "marks": 4, "options": []},
        {"text": "Define power. Write its SI unit.", "marks": 3, "options": []},
    ]},
]

# Each template is just a set of colors and fonts used by the preview
TEMPLATES = {
    "Board Classic": {"desc": "Centred serif header. The standard board-exam look.",
                      "font": "Times New Roman, serif", "align": "center", "mcq_cols": 4,
                      "accent": "#111827", "head_bg": "#FFFFFF", "head_text": "#111827",
                      "section_bg": "#FFFFFF", "border": "3px double #111827", "page_border": "none"},
    "Modern Clean": {"desc": "Left-aligned sans-serif layout. Easy to read.",
                     "font": "Segoe UI, Arial, sans-serif", "align": "left", "mcq_cols": 4,
                     "accent": "#4338CA", "head_bg": "#FFFFFF", "head_text": "#0F172A",
                     "section_bg": "#EEF2FF", "border": "none", "page_border": "none"},
    "School Formal": {"desc": "Bordered page and student details lines.",
                      "font": "Georgia, serif", "align": "center", "mcq_cols": 2,
                      "accent": "#1F2937", "head_bg": "#F9FAFB", "head_text": "#111827",
                      "section_bg": "#F3F4F6", "border": "1px solid #1F2937", "page_border": "2px solid #1F2937"},
    "Compact": {"desc": "Two-column MCQs and tighter spacing to save paper.",
                "font": "Arial, sans-serif", "align": "left", "mcq_cols": 2,
                "accent": "#334155", "head_bg": "#FFFFFF", "head_text": "#0F172A",
                "section_bg": "#F8FAFC", "border": "1px solid #CBD5E1", "page_border": "none"},
}



# ---------------- CV SAMPLE DATA ----------------
CV = {
    "name": "Ali Raza",
    "job_title": "Software Engineer",
    "email": "ali.raza@example.com",
    "phone": "+92 300 1234567",
    "city": "Lahore, Pakistan",
    "linkedin": "linkedin.com/in/aliraza-dev",
    "website": "github.com/aliraza-dev",
    "summary": ("Software engineer with 3+ years of experience building web applications in Python and "
                "JavaScript. Enjoys clean code, teamwork and solving real problems for users."),
    "education": [
        {"degree": "BS Computer Science", "school": "FAST-NUCES, Lahore", "start": "2017", "end": "2021",
         "grade": "CGPA 3.6 / 4.0", "note": "Final year project: Smart Attendance System using face recognition."},
        {"degree": "Intermediate (Pre-Engineering)", "school": "Punjab College, Lahore", "start": "2015",
         "end": "2017", "grade": "A+ (89%)", "note": ""},
    ],
    "experience": [
        {"role": "Software Engineer", "company": "Systems Ltd", "city": "Lahore", "start": "Jul 2022",
         "end": "Present", "points": ["Built REST APIs in Python (Django) used by 50,000+ customers.",
                                      "Cut page load time by 40% by adding caching.",
                                      "Mentored 2 junior developers."]},
        {"role": "Junior Developer", "company": "Arbisoft", "city": "Lahore", "start": "Aug 2021",
         "end": "Jun 2022", "points": ["Developed React front-end features for an e-learning platform.",
                                       "Wrote unit tests and fixed bugs."]},
        {"role": "Web Development Intern", "company": "10Pearls", "city": "Karachi", "start": "Jun 2020",
         "end": "Aug 2020", "points": ["Built an internal dashboard with HTML, CSS and JavaScript."]},
    ],
    "skills": [("Python", "Expert"), ("Django", "Advanced"), ("JavaScript", "Advanced"),
               ("React", "Intermediate"), ("SQL / PostgreSQL", "Advanced"), ("Git & GitHub", "Advanced")],
    "languages": ["English (Fluent)", "Urdu (Native)", "Punjabi (Native)"],
    "certifications": ["AWS Certified Cloud Practitioner (2023)", "Meta Front-End Developer Certificate (2022)"],
    "projects": ["Raza, A. & Khan, S. (2021). “Face Recognition Based Attendance for Classrooms.” "
                 "Student Research Conference, FAST-NUCES.",
                 "Open-source: PaperCraft exam paper generator (Python, Streamlit), 300+ GitHub stars."],
}

SKILL_PCT = {"Beginner": 30, "Intermediate": 55, "Advanced": 80, "Expert": 95}

# Each CV template has its own layout (see build_cv_html below)
CV_TEMPLATES = {
    "Professional": {"desc": "Navy header bar. Classic and trusted.", "accent": "#1E3A8A",
                     "font": "Segoe UI, Arial, sans-serif"},
    "Modern": {"desc": "Coloured sidebar with skill bars.", "accent": "#0D9488",
               "font": "Segoe UI, Helvetica, sans-serif"},
    "Academic": {"desc": "Serif, education first, publications.", "accent": "#7C2D12",
                 "font": "Georgia, Times New Roman, serif"},
    "Simple": {"desc": "Minimal black & white. ATS friendly.", "accent": "#111827",
               "font": "Arial, Helvetica, sans-serif"},
}

if "template" not in st.session_state:
    st.session_state.template = "Board Classic"
if "cv_template" not in st.session_state:
    st.session_state.cv_template = "Professional"

# ---------------- TOP BAR ----------------
st.markdown(
    '<div class="topbar"><div class="logo">📝 PaperCraft</div>'
    '<div class="stepinfo">Step 3 of 3 · Template & preview</div></div>',
    unsafe_allow_html=True,
)
st.progress(100)
st.write("")

# ---------------- PAPER PREVIEW ----------------
def build_paper_html(t):
    """Builds the exam paper as HTML using the chosen template colors."""
    p = PAPER
    instr = "".join(f"<li>{line}</li>" for line in p["instructions"])

    html = f"""
<div style="background:white;max-width:800px;margin:0 auto;padding:48px 56px;font-family:{t['font']};outline:{t['page_border']};outline-offset:-18px;
            color:#111827;box-shadow:0 4px 24px rgba(15,23,42,.10);border-radius:4px;">
  <div style="background:{t['head_bg']};color:{t['head_text']};border:{t['border']};
              text-align:{t['align']};padding:18px;border-radius:6px;">
    <div style="font-size:24px;font-weight:700;letter-spacing:.5px;">{p['school'].upper()}</div>
    <div style="font-size:13px;color:#6B7280;">{p['exam_type']} · {p['board']}</div>
    <div style="font-size:16px;margin-top:4px;">{p['title']}</div>
  </div>

  <table style="width:100%;margin:16px 0;font-size:14px;border-collapse:collapse;">
    <tr><td><b>Subject:</b> {p['subject']}</td><td><b>Class:</b> {p['grade']}</td>
        <td style="text-align:right;"><b>Date:</b> {p['date']}</td></tr>
    <tr><td><b>Time:</b> {p['duration']}</td><td><b>Total Marks:</b> {p['total_marks']}</td>
        <td style="text-align:right;"><b>Roll No:</b> ____________</td></tr>
    <tr><td colspan="3" style="padding-top:8px;"><b>Student Name:</b> ______________________________</td></tr>
  </table>

  <div style="font-size:13.5px;border-top:1px solid #D1D5DB;border-bottom:1px solid #D1D5DB;padding:8px 0;">
    <b>Instructions:</b><ul style="margin:4px 0 0 18px;padding:0;">{instr}</ul>
  </div>
"""
    q_num = 1
    for sec in SECTIONS:
        sec_marks = sum(q["marks"] for q in sec["questions"])
        html += f"""
  <div style="background:{t['section_bg']};color:{t['accent']};padding:8px 12px;margin:22px 0 4px;
              font-weight:700;display:flex;justify-content:space-between;border-left:4px solid {t['accent']};">
    <span>{sec['name']}</span><span>[{sec_marks} marks]</span>
  </div>
  <div style="font-size:13px;font-style:italic;color:#6B7280;margin-bottom:8px;">{sec['note']}</div>
"""
        for q in sec["questions"]:
            html += f"""
  <div style="display:flex;justify-content:space-between;font-size:14.5px;margin:10px 0 2px;">
    <span><b>Q{q_num}.</b> {q['text']}</span>
    <span style="color:#6B7280;white-space:nowrap;padding-left:12px;">({q['marks']})</span>
  </div>
"""
            if q["options"]:
                opts = "".join(
                    f'<span style="display:inline-block;width:{96 // t["mcq_cols"]}%;">({l}) {o}</span>'
                    for l, o in zip("abcd", q["options"])
                )
                html += f'<div style="font-size:14px;padding-left:28px;">{opts}</div>'
            q_num += 1

    html += """
  <div style="text-align:center;margin-top:36px;font-size:13px;color:#6B7280;">
    ✦ ✦ ✦ &nbsp; Best of Luck &nbsp; ✦ ✦ ✦
  </div>
</div>
"""
    return "\n".join(line for line in html.splitlines() if line.strip())




# ---------------- CV PREVIEW ----------------
def tidy(html):
    """Removes blank lines and indentation so Streamlit shows the HTML as HTML."""
    return "\n".join(line.strip() for line in html.splitlines() if line.strip())


def cv_mini(name, color):
    """Small drawing of each CV template for the picker cards."""
    line = '<div style="height:5px;background:#CBD5E1;border-radius:3px;margin:6px 0;width:{w}%;"></div>'
    body = "".join(line.format(w=w) for w in (90, 70, 85, 60, 80, 65))
    if name == "Modern":
        return (f'<div style="width:34%;background:{color};padding:8px;">'
                f'<div style="width:24px;height:24px;border-radius:50%;background:#FFFFFF;margin:0 auto;"></div></div>'
                f'<div style="flex:1;padding:8px;">{body}</div>')
    if name == "Professional":
        return (f'<div style="flex:1;"><div style="height:32px;background:{color};"></div>'
                f'<div style="padding:4px 8px;">{body}</div></div>')
    if name == "Academic":
        return (f'<div style="flex:1;padding:8px;text-align:center;">'
                f'<div style="font-family:Georgia,serif;font-size:10px;color:{color};font-weight:700;">CURRICULUM VITAE</div>'
                f'<div style="border-top:1px solid {color};margin:4px 0;"></div>{body}</div>')
    return (f'<div style="flex:1;padding:8px;"><div style="height:8px;background:{color};width:55%;border-radius:3px;"></div>'
            f'<div style="border-top:1px solid #D1D5DB;margin:6px 0;"></div>{body}</div>')


def exp_html(c, title_color):
    out = ""
    for x in c["experience"]:
        pts = "".join(f"<li>{p}</li>" for p in x["points"])
        out += f"""
<div style="margin-bottom:12px;">
<div style="display:flex;justify-content:space-between;">
<b style="color:{title_color};">{x['role']}</b>
<span style="color:#6B7280;font-size:13px;">{x['start']} – {x['end']}</span>
</div>
<div style="font-size:13.5px;color:#374151;">{x['company']}, {x['city']}</div>
<ul style="margin:4px 0 0 18px;padding:0;font-size:13.5px;color:#374151;">{pts}</ul>
</div>"""
    return out


def edu_html(c, title_color):
    out = ""
    for e in c["education"]:
        note = f'<div style="font-size:13px;color:#6B7280;">{e["note"]}</div>' if e["note"] else ""
        out += f"""
<div style="margin-bottom:10px;">
<div style="display:flex;justify-content:space-between;">
<b style="color:{title_color};">{e['degree']}</b>
<span style="color:#6B7280;font-size:13px;">{e['start']} – {e['end']}</span>
</div>
<div style="font-size:13.5px;color:#374151;">{e['school']} · {e['grade']}</div>
{note}
</div>"""
    return out


def build_cv_html(name, t):
    """Builds the CV as HTML. Each template uses a different layout."""
    c = CV
    a = t["accent"]
    page = (f"background:white;max-width:800px;margin:0 auto;font-family:{t['font']};color:#111827;"
            "box-shadow:0 4px 24px rgba(15,23,42,.10);border-radius:4px;overflow:hidden;")

    def heading(text, style="bar"):
        if style == "bar":
            return (f'<div style="color:{a};font-weight:700;font-size:15px;letter-spacing:1px;'
                    f'border-bottom:2px solid {a};padding-bottom:3px;margin:20px 0 10px;">{text.upper()}</div>')
        if style == "serif":
            return (f'<div style="color:{a};font-weight:700;font-size:16px;font-variant:small-caps;'
                    f'border-bottom:1px solid {a};padding-bottom:2px;margin:20px 0 10px;">{text}</div>')
        return (f'<div style="font-weight:700;font-size:14px;letter-spacing:1px;'
                f'border-bottom:1px solid #9CA3AF;padding-bottom:2px;margin:18px 0 8px;">{text.upper()}</div>')

    if name == "Professional":
        skills = "".join(
            f'<div style="width:48%;display:inline-block;font-size:13.5px;margin:3px 0;">{s} '
            f'<span style="color:{a};letter-spacing:2px;">{"●" * (SKILL_PCT[lvl] // 20)}'
            f'<span style="color:#CBD5E1;">{"●" * (5 - SKILL_PCT[lvl] // 20)}</span></span></div>'
            for s, lvl in c["skills"]
        )
        html = f"""
<div style="{page}">
<div style="background:{a};color:white;padding:30px 44px;">
<div style="font-size:32px;font-weight:700;">{c['name']}</div>
<div style="font-size:16px;color:#BFDBFE;margin-top:2px;">{c['job_title']}</div>
<div style="font-size:13px;margin-top:12px;color:#E0E7FF;">✉ {c['email']} &nbsp;·&nbsp; ☎ {c['phone']} &nbsp;·&nbsp; 📍 {c['city']}<br>in {c['linkedin']} &nbsp;·&nbsp; ⌂ {c['website']}</div>
</div>
<div style="padding:10px 44px 36px;">
{heading('Profile')}
<div style="font-size:14px;color:#374151;line-height:1.6;">{c['summary']}</div>
{heading('Work Experience')}
{exp_html(c, '#111827')}
{heading('Education')}
{edu_html(c, '#111827')}
{heading('Skills')}
<div>{skills}</div>
{heading('Certifications')}
<div style="font-size:13.5px;color:#374151;">{'<br>'.join(c['certifications'])}</div>
{heading('Languages')}
<div style="font-size:13.5px;color:#374151;">{' · '.join(c['languages'])}</div>
</div>
</div>"""

    elif name == "Modern":
        initials = "".join(w[0] for w in c["name"].split()[:2])
        bars = "".join(
            f'<div style="font-size:13px;margin-top:8px;">{s}</div>'
            f'<div style="background:rgba(255,255,255,.3);height:6px;border-radius:3px;">'
            f'<div style="background:white;height:6px;border-radius:3px;width:{SKILL_PCT[lvl]}%;"></div></div>'
            for s, lvl in c["skills"]
        )
        side_h = 'style="font-size:13px;font-weight:700;letter-spacing:1.5px;margin:22px 0 6px;color:#CCFBF1;"'
        html = f"""
<div style="{page}display:flex;">
<div style="width:34%;background:{a};color:white;padding:32px 22px;">
<div style="width:86px;height:86px;border-radius:50%;background:white;color:{a};font-size:32px;font-weight:700;text-align:center;line-height:86px;margin:0 auto;">{initials}</div>
<div {side_h}>CONTACT</div>
<div style="font-size:12.5px;line-height:1.9;word-break:break-word;">✉ {c['email']}<br>☎ {c['phone']}<br>📍 {c['city']}<br>in {c['linkedin']}<br>⌂ {c['website']}</div>
<div {side_h}>SKILLS</div>
{bars}
<div {side_h}>LANGUAGES</div>
<div style="font-size:12.5px;line-height:1.8;">{'<br>'.join(c['languages'])}</div>
<div {side_h}>CERTIFICATIONS</div>
<div style="font-size:12.5px;line-height:1.6;">{'<br><br>'.join(c['certifications'])}</div>
</div>
<div style="flex:1;padding:32px 30px;">
<div style="font-size:34px;font-weight:800;color:#0F172A;line-height:1.1;">{c['name']}</div>
<div style="font-size:16px;color:{a};font-weight:600;margin-top:4px;">{c['job_title']}</div>
{heading('About Me')}
<div style="font-size:14px;color:#374151;line-height:1.6;">{c['summary']}</div>
{heading('Experience')}
{exp_html(c, a)}
{heading('Education')}
{edu_html(c, a)}
</div>
</div>"""

    elif name == "Academic":
        pubs = "".join(f"<li style='margin-bottom:6px;'>{p}</li>" for p in c["projects"])
        skills = ", ".join(s for s, _ in c["skills"])
        html = f"""
<div style="{page}padding:44px 56px;">
<div style="text-align:center;">
<div style="font-size:13px;letter-spacing:3px;color:{a};">CURRICULUM VITAE</div>
<div style="font-size:30px;font-weight:700;margin-top:6px;">{c['name']}</div>
<div style="font-size:15px;font-style:italic;color:#4B5563;">{c['job_title']}</div>
<div style="font-size:13px;color:#374151;margin-top:8px;">{c['city']} · {c['phone']} · {c['email']}<br>{c['linkedin']} · {c['website']}</div>
</div>
{heading('Education', 'serif')}
{edu_html(c, '#111827')}
{heading('Research Summary', 'serif')}
<div style="font-size:14px;color:#374151;line-height:1.7;text-align:justify;">{c['summary']}</div>
{heading('Publications & Projects', 'serif')}
<ol style="margin:0 0 0 18px;padding:0;font-size:13.5px;color:#374151;">{pubs}</ol>
{heading('Professional Experience', 'serif')}
{exp_html(c, '#111827')}
{heading('Certifications', 'serif')}
<div style="font-size:13.5px;color:#374151;">{'<br>'.join(c['certifications'])}</div>
{heading('Skills & Languages', 'serif')}
<div style="font-size:13.5px;color:#374151;"><b>Technical:</b> {skills}<br><b>Languages:</b> {', '.join(c['languages'])}</div>
{heading('References', 'serif')}
<div style="font-size:13.5px;color:#374151;font-style:italic;">Available on request.</div>
</div>"""

    else:  # Simple
        skills = " · ".join(s for s, _ in c["skills"])
        html = f"""
<div style="{page}padding:40px 52px;">
<div style="font-size:28px;font-weight:700;">{c['name']}</div>
<div style="font-size:15px;color:#374151;">{c['job_title']}</div>
<div style="font-size:13px;color:#4B5563;margin-top:6px;">{c['email']} | {c['phone']} | {c['city']} | {c['linkedin']}</div>
{heading('Summary', 'plain')}
<div style="font-size:14px;line-height:1.6;">{c['summary']}</div>
{heading('Experience', 'plain')}
{exp_html(c, '#111827')}
{heading('Education', 'plain')}
{edu_html(c, '#111827')}
{heading('Skills', 'plain')}
<div style="font-size:13.5px;">{skills}</div>
{heading('Certifications', 'plain')}
<div style="font-size:13.5px;">{'<br>'.join(c['certifications'])}</div>
{heading('Languages', 'plain')}
<div style="font-size:13.5px;">{', '.join(c['languages'])}</div>
</div>"""

    return tidy(html)


def cv_page():
    """CV template picker + live CV preview."""
    st.markdown('<h3 class="title">📄 Choose a CV Template</h3>'
                '<p class="sub">4 pre-built designs. Click one and the CV preview updates instantly.</p>',
                unsafe_allow_html=True)

    cols = st.columns(4)
    for col, (name, t) in zip(cols, CV_TEMPLATES.items()):
        with col:
            active = "active" if st.session_state.cv_template == name else ""
            st.markdown(
                f'<div class="tcard cv {active}"><div class="cvthumb">{cv_mini(name, t["accent"])}</div>'
                f'<h4>{name}</h4><p>{t["desc"]}</p></div>',
                unsafe_allow_html=True,
            )
            label = "✓ Selected" if active else "Use this"
            if st.button(label, key=f"cvpick_{name}", use_container_width=True,
                         type="primary" if active else "secondary"):
                st.session_state.cv_template = name
                st.rerun()

    st.write("")
    st.write("")

    chosen = st.session_state.cv_template
    st.markdown(f'<h3 class="title">👀 CV Preview — {chosen}</h3>'
                '<p class="sub">This is how your CV will look when printed (A4).</p>', unsafe_allow_html=True)

    cv_html = build_cv_html(chosen, CV_TEMPLATES[chosen])
    st.markdown(cv_html, unsafe_allow_html=True)

    st.write("")
    st.write("")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("← Back to CV Form", use_container_width=True, key="cv_back"):
            st.info("This would go back to the CV Generator form (Person 2).")
    with c2:
        full_page = (f"<html><head><meta charset='utf-8'><title>{CV['name']} - CV</title></head>"
                     f"<body style='background:#fff;'>{cv_html}</body></html>")
        st.download_button("⬇️ Download CV (HTML)", data=full_page, key="cv_download",
                           file_name=f"{CV['name'].replace(' ', '_')}_CV.html", mime="text/html",
                           use_container_width=True)
    with c3:
        if st.button("🖨️ Print CV", type="primary", use_container_width=True, key="cv_print"):
            st.success("Open the downloaded file and press Ctrl + P to print.")


def paper_page():
    """Paper template picker + paper preview (same as before)."""
    # ---------------- TEMPLATE PICKER ----------------
    st.markdown('<h3 class="title">🎨 Choose a Template</h3>'
                '<p class="sub">Click a style. The preview below updates instantly.</p>', unsafe_allow_html=True)

    cols = st.columns(4)
    for col, (name, t) in zip(cols, TEMPLATES.items()):
        with col:
            active = "active" if st.session_state.template == name else ""
            st.markdown(
                f"""
    <div class="tcard {active}">
      <div class="thumb" style="background:{t['head_bg']};border:{t['border']};">
        <div style="background:{t['accent']};width:70%;margin:0 auto 10px;"></div>
        <div style="background:{t['section_bg']};border:1px solid #E5E7EB;width:100%;height:12px;"></div>
        <div style="background:#CBD5E1;width:90%;"></div>
        <div style="background:#CBD5E1;width:75%;"></div>
        <div style="background:#CBD5E1;width:85%;"></div>
      </div>
      <h4>{name}</h4><p>{t['desc']}</p>
    </div>
    """,
                unsafe_allow_html=True,
            )
            label = "✓ Selected" if active else "Use this"
            if st.button(label, key=f"pick_{name}", use_container_width=True,
                         type="primary" if active else "secondary"):
                st.session_state.template = name
                st.rerun()

    st.write("")
    st.write("")


    chosen = st.session_state.template
    st.markdown(f'<h3 class="title">👀 Paper Preview — {chosen}</h3>'
                '<p class="sub">This is how the final printed paper will look (A4).</p>', unsafe_allow_html=True)

    paper_html = build_paper_html(TEMPLATES[chosen])
    st.markdown(paper_html, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # ---------------- ACTIONS ----------------
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        if st.button("← Back to Questions", use_container_width=True):
            st.info("This would go back to the Paper Details form (Person 2).")
    with c2:
        full_page = f"<html><head><meta charset='utf-8'><title>{PAPER['title']}</title></head>" \
                    f"<body style='background:#fff;'>{paper_html}</body></html>"
        st.download_button("⬇️ Download Paper (HTML)", data=full_page,
                           file_name="exam_paper.html", mime="text/html", use_container_width=True)
    with c3:
        if st.button("🖨️ Print Paper", type="primary", use_container_width=True):
            st.success("Open the downloaded file and press Ctrl + P to print.")


# ---------------- TABS ----------------
tab_paper, tab_cv = st.tabs(["📝 Exam Paper Templates", "📄 CV Templates"])
with tab_paper:
    paper_page()
with tab_cv:
    cv_page()
