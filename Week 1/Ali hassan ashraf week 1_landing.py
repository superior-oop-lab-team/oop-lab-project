"""
PERSON 1 - Landing / Home Page (Paper Generator + CV Generator)
Run:  streamlit run person1_landing.py
Needs only:  pip install streamlit
"""

import streamlit as st

st.set_page_config(page_title="PaperCraft - Home", page_icon="📝", layout="wide")

# ---------------- STYLE (light theme) ----------------
st.markdown(
    """
<style>
.stApp { background: #FFFFFF; color: #0F172A; }
header[data-testid="stHeader"] { display: none; }
.block-container { max-width: 1100px; padding-top: 1.5rem; }

.navbar { display:flex; justify-content:space-between; align-items:center;
          padding:12px 0; border-bottom:1px solid #E2E8F0; margin-bottom:40px; }
.logo { font-size:22px; font-weight:700; color:#4338CA; }
.navlinks span { margin-left:24px; color:#475569; font-size:15px; }

.hero { text-align:center; padding:30px 10px 10px; }
.badge { display:inline-block; background:#EEF2FF; color:#3730A3; padding:6px 14px;
         border-radius:999px; font-size:13px; font-weight:600; margin-bottom:18px; }
.hero h1 { font-size:46px; line-height:1.15; margin:0 0 16px; color:#0F172A; }
.hero h1 span { color:#4338CA; }
.hero h1 em { color:#0D9488; font-style:normal; }
.hero p { font-size:18px; color:#475569; max-width:680px; margin:0 auto 26px; }

.stats { display:flex; justify-content:center; gap:60px; margin:30px 0 50px; }
.stat b { display:block; font-size:28px; color:#0F172A; }
.stat small { color:#64748B; font-size:14px; }

.section-title { text-align:center; font-size:30px; font-weight:700; margin:50px 0 8px; color:#0F172A; }
.section-sub { text-align:center; color:#64748B; margin-bottom:30px; }

.product { border-radius:18px; padding:28px; height:100%; border:1px solid #E2E8F0;
           box-shadow:0 2px 8px rgba(15,23,42,.06); }
.product.paper { background:linear-gradient(160deg,#EEF2FF 0%,#FFFFFF 60%); }
.product.cv { background:linear-gradient(160deg,#F0FDFA 0%,#FFFFFF 60%); }
.product .tag { display:inline-block; font-size:12px; font-weight:700; padding:4px 12px;
                border-radius:999px; margin-bottom:12px; }
.product.paper .tag { background:#E0E7FF; color:#3730A3; }
.product.cv .tag { background:#CCFBF1; color:#115E59; }
.product h3 { margin:0 0 8px; font-size:24px; color:#0F172A; }
.product p { color:#475569; font-size:15px; margin:0 0 14px; }
.product ul { margin:0; padding-left:20px; color:#334155; font-size:14.5px; line-height:1.9; }

.card { background:#FFFFFF; border:1px solid #E2E8F0; border-radius:14px; padding:24px;
        height:100%; box-shadow:0 1px 3px rgba(15,23,42,.06); }
.card .icon { font-size:30px; }
.card h4 { margin:10px 0 6px; font-size:18px; color:#0F172A; }
.card p { color:#475569; font-size:14.5px; margin:0; }
.card.teal { border-top:4px solid #0D9488; }
.card.indigo { border-top:4px solid #4338CA; }

.tplrow { display:flex; gap:16px; justify-content:center; flex-wrap:wrap; margin-bottom:10px; }
.tpl { width:200px; background:#FFFFFF; border:1px solid #E2E8F0; border-radius:12px; padding:12px;
       text-align:center; box-shadow:0 1px 3px rgba(15,23,42,.05); }
.tpl .mini { height:120px; border-radius:6px; border:1px solid #E5E7EB; margin-bottom:8px;
             overflow:hidden; display:flex; text-align:left; }
.tpl b { font-size:14px; color:#0F172A; }
.tpl small { display:block; color:#64748B; font-size:12px; }

.step { text-align:center; padding:10px; }
.step .num { width:46px; height:46px; line-height:46px; border-radius:50%; background:#4338CA;
             color:white; font-weight:700; font-size:18px; margin:0 auto 12px; }
.step .num.teal { background:#0D9488; }
.step h4 { margin:0 0 6px; color:#0F172A; }
.step p { color:#475569; font-size:14px; }

.cta { background:linear-gradient(135deg,#4338CA,#0D9488); border-radius:18px; padding:44px;
       text-align:center; color:white; margin:60px 0 20px; }
.cta h2 { color:white; margin:0 0 10px; font-size:30px; }
.cta p { color:#E0E7FF; margin:0; font-size:16px; }

.footer { text-align:center; color:#94A3B8; font-size:13px; padding:30px 0 10px;
          border-top:1px solid #E2E8F0; margin-top:40px; }

div.stButton > button { background:#4338CA; color:white; border:none; border-radius:10px;
                        padding:12px 28px; font-size:16px; font-weight:600; }
div.stButton > button:hover { background:#3730A3; color:white; }
</style>
""",
    unsafe_allow_html=True,
)

# ---------------- SAMPLE DATA ----------------
PAPER_FEATURES = [
    ("⚡", "Fast Paper Creation", "Make a full exam paper in under 5 minutes, not hours."),
    ("🧩", "All Question Types", "MCQs, True/False, Fill in the blanks, Short and Long questions."),
    ("🎨", "4 Paper Templates", "Board Classic, Modern Clean, School Formal and Compact layouts."),
    ("🧮", "Auto Marks Count", "Total marks are calculated automatically as you add questions."),
    ("🖨️", "Print Ready", "Download a clean A4 paper ready to print or share."),
    ("🏫", "For Every School", "Works for Federal Board, BISE, Cambridge and school tests."),
]

CV_FEATURES = [
    ("📄", "4 Pre-built CV Templates", "Professional, Modern, Academic and Simple designs ready to use."),
    ("✍️", "Guided CV Form", "Fill in contact, education, experience and skills step by step."),
    ("👀", "Live CV Preview", "Switch templates and see your CV change instantly."),
    ("🤖", "ATS Friendly", "Clean layouts that job portals and recruiters can read easily."),
    ("🎓", "For Students & Teachers", "Great for fresh graduates, job seekers and teaching staff."),
    ("⬇️", "One-click Download", "Save your finished CV and print or email it right away."),
]

CV_TEMPLATES = [
    ("Professional", "Navy header, classic layout", "#1E3A8A", "header"),
    ("Modern", "Coloured sidebar, bold look", "#0D9488", "sidebar"),
    ("Academic", "Serif, education first", "#7C2D12", "serif"),
    ("Simple", "Minimal black & white", "#111827", "plain"),
]

PAPER_STEPS = [
    ("1", "Enter Details", "Add school name, subject, class, date and total marks."),
    ("2", "Add Questions", "Type your MCQs, True/False and short questions with marks."),
    ("3", "Pick a Template", "Select a paper style and see a live preview."),
    ("4", "Download & Print", "Get your finished exam paper in one click."),
]

CV_STEPS = [
    ("1", "Personal Info", "Add your name, job title, phone, email and city."),
    ("2", "Education & Work", "List your degrees, jobs and internships."),
    ("3", "Skills", "Add your skills, languages and certifications."),
    ("4", "Pick a CV Template", "Choose a design, preview and download your CV."),
]

STATS = [("12,500+", "Papers created"), ("8,200+", "CVs built"), ("850+", "Schools"), ("4.9 ★", "User rating")]

TESTIMONIALS = [
    ("“I used to spend my whole weekend typing papers. Now it takes 10 minutes.”",
     "Ayesha Khan", "Physics Teacher, Lahore"),
    ("“I made my CV with the Modern template and got two interview calls in a week.”",
     "Hamza Iqbal", "BS Computer Science graduate, Islamabad"),
    ("“The paper templates look so professional. Our principal loved them.”",
     "Usman Ali", "Vice Principal, Karachi"),
]


def mini_cv(color, style):
    """Tiny drawing of a CV template used on the landing page."""
    line = '<div style="height:5px;background:#CBD5E1;border-radius:3px;margin:5px 0;width:{w}%;"></div>'
    body = "".join(line.format(w=w) for w in (90, 75, 85, 60, 80))
    if style == "sidebar":
        return (f'<div style="width:35%;background:{color};"></div>'
                f'<div style="flex:1;padding:8px;">{body}</div>')
    if style == "header":
        return (f'<div style="flex:1;"><div style="height:30px;background:{color};"></div>'
                f'<div style="padding:8px;">{body}</div></div>')
    if style == "serif":
        return (f'<div style="flex:1;padding:8px;text-align:center;">'
                f'<div style="font-family:Georgia,serif;font-size:11px;color:{color};font-weight:700;">CURRICULUM VITAE</div>'
                f'<div style="border-top:1px solid {color};margin:4px 0;"></div>{body}</div>')
    return (f'<div style="flex:1;padding:8px;"><div style="height:7px;background:{color};width:55%;border-radius:3px;"></div>'
            f'<div style="border-top:1px solid #E5E7EB;margin:6px 0;"></div>{body}</div>')


# ---------------- NAVBAR ----------------
st.markdown(
    """
<div class="navbar">
  <div class="logo">📝 PaperCraft</div>
  <div class="navlinks"><span>Home</span><span>Paper Generator</span><span>CV Generator</span><span>How it works</span><span>Contact</span></div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------- HERO ----------------
st.markdown(
    """
<div class="hero">
  <div class="badge">✨ New: CV Generator with ready-made templates</div>
  <h1>Create <span>exam papers</span> and <em>professional CVs</em><br>in minutes, not hours</h1>
  <p>PaperCraft helps teachers write and print clean exam papers, and helps students and job seekers
     build a polished CV. Fill a simple form, choose a template, and you are done.</p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns([1.5, 1, 1, 1.5])
with c2:
    if st.button("📝 Create Paper", use_container_width=True, key="hero_paper"):
        st.success("Next screen: Paper Details form (Person 2).")
with c3:
    if st.button("📄 Build My CV", use_container_width=True, key="hero_cv"):
        st.success("Next screen: CV form (Person 2).")

stats_html = "".join(f'<div class="stat"><b>{n}</b><small>{l}</small></div>' for n, l in STATS)
st.markdown(f'<div class="stats">{stats_html}</div>', unsafe_allow_html=True)

# ---------------- TWO PRODUCTS ----------------
st.markdown('<div class="section-title">Two tools, one place</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Pick what you want to make today</div>', unsafe_allow_html=True)

p1, p2 = st.columns(2, gap="large")
with p1:
    st.markdown(
        """
<div class="product paper">
  <div class="tag">FOR TEACHERS</div>
  <h3>📝 Paper Generator</h3>
  <p>Make board-style exam papers with sections, marks and instructions.</p>
  <ul>
    <li>MCQs, True/False, short and long questions</li>
    <li>Automatic marks total</li>
    <li>4 printable paper templates</li>
  </ul>
</div>
""",
        unsafe_allow_html=True,
    )
    if st.button("Start a Paper →", use_container_width=True, key="prod_paper"):
        st.success("Opening Paper Details form...")
with p2:
    st.markdown(
        """
<div class="product cv">
  <div class="tag">FOR STUDENTS & JOB SEEKERS</div>
  <h3>📄 CV Generator</h3>
  <p>Build a clean, professional CV that recruiters actually read.</p>
  <ul>
    <li>Contact, education, experience and skills</li>
    <li>Live preview while you type</li>
    <li>4 pre-built CV templates</li>
  </ul>
</div>
""",
        unsafe_allow_html=True,
    )
    if st.button("Start a CV →", use_container_width=True, key="prod_cv"):
        st.success("Opening CV form...")

# ---------------- FEATURES ----------------
st.markdown('<div class="section-title">Everything you need</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Simple tools that save hours every week</div>', unsafe_allow_html=True)

tab_paper, tab_cv = st.tabs(["📝 Paper Generator features", "📄 CV Generator features"])
for tab, items, accent in ((tab_paper, PAPER_FEATURES, "indigo"), (tab_cv, CV_FEATURES, "teal")):
    with tab:
        st.write("")
        for row_start in range(0, len(items), 3):
            cols = st.columns(3)
            for col, (icon, title, text) in zip(cols, items[row_start:row_start + 3]):
                with col:
                    st.markdown(
                        f'<div class="card {accent}"><div class="icon">{icon}</div><h4>{title}</h4><p>{text}</p></div>',
                        unsafe_allow_html=True,
                    )
            st.write("")

# ---------------- CV TEMPLATE SHOWCASE ----------------
st.markdown('<div class="section-title">Pre-built CV templates</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Choose a look that fits your field</div>', unsafe_allow_html=True)

tpl_html = "".join(
    f'<div class="tpl"><div class="mini">{mini_cv(color, style)}</div><b>{name}</b><small>{desc}</small></div>'
    for name, desc, color, style in CV_TEMPLATES
)
st.markdown(f'<div class="tplrow">{tpl_html}</div>', unsafe_allow_html=True)

# ---------------- HOW IT WORKS ----------------
st.markdown('<div class="section-title">How it works</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Four easy steps for each tool</div>', unsafe_allow_html=True)

for label, steps, color in (("📝 Exam paper", PAPER_STEPS, ""), ("📄 CV", CV_STEPS, "teal")):
    st.markdown(f"**{label}**")
    cols = st.columns(4)
    for col, (num, title, text) in zip(cols, steps):
        with col:
            st.markdown(
                f'<div class="step"><div class="num {color}">{num}</div><h4>{title}</h4><p>{text}</p></div>',
                unsafe_allow_html=True,
            )
    st.write("")

# ---------------- TESTIMONIALS ----------------
st.markdown('<div class="section-title">Loved by teachers and students</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">What our users say</div>', unsafe_allow_html=True)

cols = st.columns(3)
for col, (quote, name, role) in zip(cols, TESTIMONIALS):
    with col:
        st.markdown(
            f'<div class="card"><p style="font-style:italic;">{quote}</p>'
            f'<h4 style="margin-top:14px;font-size:15px;">{name}</h4>'
            f'<p style="font-size:13px;color:#64748B;">{role}</p></div>',
            unsafe_allow_html=True,
        )

# ---------------- CALL TO ACTION ----------------
st.markdown(
    """
<div class="cta">
  <h2>Ready to get started?</h2>
  <p>Make your first exam paper or CV today. It is free, fast and needs no sign up.</p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns([1.5, 1, 1, 1.5])
with c2:
    if st.button("Create Paper →", use_container_width=True, key="cta_paper"):
        st.balloons()
        st.success("Let's go! Opening Paper Details form...")
with c3:
    if st.button("Build CV →", use_container_width=True, key="cta_cv"):
        st.balloons()
        st.success("Let's go! Opening CV form...")

# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">© 2026 PaperCraft · Exam Papers & CVs · Privacy · Terms</div>',
    unsafe_allow_html=True,
)
