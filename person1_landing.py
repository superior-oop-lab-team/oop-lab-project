"""
PERSON 1 - Landing / Home Page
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
.hero h1 { font-size:48px; line-height:1.15; margin:0 0 16px; color:#0F172A; }
.hero h1 span { color:#4338CA; }
.hero p { font-size:18px; color:#475569; max-width:650px; margin:0 auto 26px; }

.stats { display:flex; justify-content:center; gap:60px; margin:30px 0 50px; }
.stat b { display:block; font-size:28px; color:#0F172A; }
.stat small { color:#64748B; font-size:14px; }

.section-title { text-align:center; font-size:30px; font-weight:700; margin:50px 0 8px; color:#0F172A; }
.section-sub { text-align:center; color:#64748B; margin-bottom:30px; }

.card { background:#FFFFFF; border:1px solid #E2E8F0; border-radius:14px; padding:24px;
        height:100%; box-shadow:0 1px 3px rgba(15,23,42,.06); }
.card .icon { font-size:30px; }
.card h4 { margin:10px 0 6px; font-size:18px; color:#0F172A; }
.card p { color:#475569; font-size:14.5px; margin:0; }

.step { text-align:center; padding:10px; }
.step .num { width:46px; height:46px; line-height:46px; border-radius:50%; background:#4338CA;
             color:white; font-weight:700; font-size:18px; margin:0 auto 12px; }
.step h4 { margin:0 0 6px; color:#0F172A; }
.step p { color:#475569; font-size:14px; }

.cta { background:linear-gradient(135deg,#4338CA,#6366F1); border-radius:18px; padding:44px;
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
FEATURES = [
    ("⚡", "Fast Paper Creation", "Make a full exam paper in under 5 minutes, not hours."),
    ("🧩", "All Question Types", "MCQs, True/False, Fill in the blanks, Short and Long questions."),
    ("🎨", "Beautiful Templates", "Choose from 4 ready-made professional paper layouts."),
    ("🧮", "Auto Marks Count", "Total marks are calculated automatically as you add questions."),
    ("🖨️", "Print Ready", "Download a clean A4 paper ready to print or share."),
    ("🏫", "For Every School", "Works for Federal Board, BISE, Cambridge and school tests."),
]

STEPS = [
    ("1", "Enter Details", "Add school name, subject, class, date and total marks."),
    ("2", "Add Questions", "Type your MCQs, True/False and short questions with marks."),
    ("3", "Pick a Template", "Select a style you like and see a live preview."),
    ("4", "Download & Print", "Get your finished exam paper in one click."),
]

STATS = [("12,500+", "Papers created"), ("850+", "Schools"), ("4.9 ★", "Teacher rating")]

TESTIMONIALS = [
    ("“I used to spend my whole weekend typing papers. Now it takes 10 minutes.”",
     "Ayesha Khan", "Physics Teacher, Lahore"),
    ("“The templates look so professional. Our principal loved them.”",
     "Usman Ali", "Vice Principal, Karachi"),
    ("“Very simple to use. Even our senior teachers learned it in one day.”",
     "Sana Tariq", "Head of English, Islamabad"),
]

# ---------------- NAVBAR ----------------
st.markdown(
    """
<div class="navbar">
  <div class="logo">📝 PaperCraft</div>
  <div class="navlinks"><span>Home</span><span>Features</span><span>How it works</span><span>Contact</span></div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------- HERO ----------------
st.markdown(
    """
<div class="hero">
  <div class="badge">✨ Free for teachers</div>
  <h1>Create professional exam papers<br><span>in minutes, not hours</span></h1>
  <p>PaperCraft helps teachers write, format and print clean exam papers.
     Add your questions, choose a template, and your paper is ready.</p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([2, 1, 2])
with c2:
    if st.button("🚀 Create Paper", use_container_width=True, key="hero_btn"):
        st.success("Great! Next screen: Paper Details form (Person 2).")

stats_html = "".join(f'<div class="stat"><b>{n}</b><small>{l}</small></div>' for n, l in STATS)
st.markdown(f'<div class="stats">{stats_html}</div>', unsafe_allow_html=True)

# ---------------- FEATURES ----------------
st.markdown('<div class="section-title">Everything you need</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Simple tools that save teachers hours every week</div>', unsafe_allow_html=True)

for row_start in range(0, len(FEATURES), 3):
    cols = st.columns(3)
    for col, (icon, title, text) in zip(cols, FEATURES[row_start:row_start + 3]):
        with col:
            st.markdown(
                f'<div class="card"><div class="icon">{icon}</div><h4>{title}</h4><p>{text}</p></div>',
                unsafe_allow_html=True,
            )
    st.write("")

# ---------------- HOW IT WORKS ----------------
st.markdown('<div class="section-title">How it works</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Four easy steps from blank page to printed paper</div>', unsafe_allow_html=True)

cols = st.columns(4)
for col, (num, title, text) in zip(cols, STEPS):
    with col:
        st.markdown(
            f'<div class="step"><div class="num">{num}</div><h4>{title}</h4><p>{text}</p></div>',
            unsafe_allow_html=True,
        )

# ---------------- TESTIMONIALS ----------------
st.markdown('<div class="section-title">Loved by teachers</div>', unsafe_allow_html=True)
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
  <h2>Ready to make your first paper?</h2>
  <p>It is free, fast and needs no sign up.</p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([2, 1, 2])
with c2:
    if st.button("Get Started →", use_container_width=True, key="cta_btn"):
        st.balloons()
        st.success("Let's go! Opening Paper Details form...")

# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">© 2026 PaperCraft · Made for teachers · Privacy · Terms</div>',
    unsafe_allow_html=True,
)
