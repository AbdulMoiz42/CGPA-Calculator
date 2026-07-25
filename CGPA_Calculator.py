"""
GradeTrack — SGPA & CGPA Calculator
A clean, professional Streamlit app built on top of OOP-based GPA logic.
Run with: streamlit run cgpa_calculator_app.py
"""

import streamlit as st

# ----------------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="GradeTrack | SGPA & CGPA Calculator",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------------
# CUSTOM CSS — professional navy + gold theme (with fixed input contrast)
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    /* ---------- Base ---------- */
    .stApp {
        background: linear-gradient(180deg, #0B1220 0%, #0F172A 100%);
        color: #E2E8F0;
    }
    section[data-testid="stSidebar"] {
        background-color: #0B1220;
        border-right: 1px solid #1E293B;
    }
    section[data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    h1, h2, h3, h4, h5 {
        color: #F8FAFC !important;
        font-weight: 700 !important;
    }
    p, li, label {
        color: #CBD5E1 !important;
    }
    hr { border-color: #1E293B; }

    /* ---------- Hero ---------- */
    .hero-wrap {
        background: linear-gradient(135deg, #16213E 0%, #0F1B33 100%);
        border: 1px solid #22304F;
        border-radius: 18px;
        padding: 2.6rem 2.4rem;
        margin-bottom: 1.8rem;
    }
    .hero-badge {
        display: inline-block;
        background-color: rgba(250, 204, 21, 0.12);
        color: #FACC15 !important;
        border: 1px solid rgba(250, 204, 21, 0.35);
        padding: 0.25rem 0.9rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 0.9rem;
    }
    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        color: #F8FAFC !important;
        line-height: 1.15;
        margin-bottom: 0.6rem;
    }
    .hero-title .accent { color: #FACC15 !important; }
    .hero-subtitle {
        font-size: 1.05rem;
        color: #94A3B8 !important;
        max-width: 640px;
        margin-bottom: 0;
    }

    /* ---------- Stat strip ---------- */
    .stat-box {
        background-color: #131E36;
        border: 1px solid #22304F;
        border-radius: 12px;
        padding: 1rem 0.5rem;
        text-align: center;
    }
    .stat-value {
        font-size: 1.6rem;
        font-weight: 800;
        color: #FACC15 !important;
    }
    .stat-label {
        font-size: 0.8rem;
        color: #94A3B8 !important;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    /* ---------- Feature cards ---------- */
    .card {
        background-color: #131E36;
        border: 1px solid #22304F;
        border-radius: 16px;
        padding: 1.6rem 1.7rem;
        height: 100%;
    }
    .card-icon {
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
    }
    .card h3 {
        margin-top: 0.2rem !important;
        margin-bottom: 0.5rem !important;
        font-size: 1.25rem !important;
    }
    .card p {
        color: #94A3B8 !important;
        font-size: 0.95rem;
        margin-bottom: 0;
    }

    /* ---------- Result / metric box ---------- */
    .metric-box {
        background: linear-gradient(135deg, #16213E 0%, #101B33 100%);
        border: 1px solid #FACC15;
        border-radius: 16px;
        padding: 1.6rem;
        text-align: center;
        margin: 0.6rem 0 1rem 0;
    }
    .metric-value {
        font-size: 2.6rem;
        font-weight: 800;
        color: #FACC15 !important;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #CBD5E1 !important;
        letter-spacing: 0.03em;
        text-transform: uppercase;
        margin-top: 0.2rem;
    }

    /* ---------- Semester rows ---------- */
    .semester-row {
        background-color: #131E36;
        border: 1px solid #22304F;
        border-radius: 10px;
        padding: 0.7rem 1.1rem;
        margin-bottom: 0.5rem;
        display: flex;
        justify-content: space-between;
        color: #E2E8F0 !important;
    }
    .semester-row b { color: #FACC15 !important; }

    /* ---------- Buttons ---------- */
    .stButton>button, .stFormSubmitButton>button {
        background-color: #FACC15;
        color: #0F172A !important;
        font-weight: 700;
        border-radius: 8px;
        border: none;
        padding: 0.6rem 1.4rem;
    }
    .stButton>button:hover, .stFormSubmitButton>button:hover {
        background-color: #EAB308;
        color: #0F172A !important;
    }
    .stButton>button p, .stFormSubmitButton>button p {
        color: #0F172A !important;
        font-weight: 700;
    }

    /* ---------- Inputs: dark field + light readable text ---------- */
    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background-color: #1E293B !important;
        color: #F8FAFC !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    .stTextInput input::placeholder {
        color: #64748B !important;
    }
    .stNumberInput button {
        background-color: #1E293B !important;
        border-color: #334155 !important;
    }
    /* Selectbox closed state */
    div[data-baseweb="select"] > div {
        background-color: #1E293B !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="select"] * {
        color: #F8FAFC !important;
    }
    /* Selectbox open dropdown menu (rendered in a portal) */
    ul[data-testid="stSelectboxVirtualDropdown"] {
        background-color: #1E293B !important;
    }
    ul[data-testid="stSelectboxVirtualDropdown"] li {
        color: #F8FAFC !important;
        background-color: #1E293B !important;
    }
    ul[data-testid="stSelectboxVirtualDropdown"] li:hover {
        background-color: #334155 !important;
    }
    /* Radio buttons */
    .stRadio label, .stRadio p {
        color: #E2E8F0 !important;
    }
    /* Alerts */
    div[data-testid="stAlert"] p {
        color: inherit !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# BACKEND LOGIC (OOP) — grade scale, SGPA object, CGPA aggregator
# ----------------------------------------------------------------------------
GRADE_SCALE = {
    "A+": 4.00, "A": 4.00, "A-": 3.67,
    "B+": 3.33, "B": 3.00, "B-": 2.67,
    "C+": 2.33, "C": 2.00, "C-": 1.67,
    "D+": 1.33, "D": 1.00, "F": 0.00,
}


class Semester:
    """Represents one semester's SGPA record — mirrors the original `sgpa` class."""

    def __init__(self, name, courses):
        self.name = name
        self.courses = courses  # list of dicts: {subject, grade, credit_hours}
        self.total_credit_hours = sum(c["credit_hours"] for c in courses)
        self.gpa = self._calculate_gpa()

    def _calculate_gpa(self):
        total_points = sum(
            GRADE_SCALE[c["grade"]] * c["credit_hours"] for c in self.courses
        )
        return total_points / self.total_credit_hours if self.total_credit_hours else 0.0


class CGPACalculator:
    """Aggregates multiple Semester objects — mirrors the original `CGPA` class."""

    @staticmethod
    def from_semesters(semesters):
        total_points = sum(s.gpa * s.total_credit_hours for s in semesters)
        total_credit_hours = sum(s.total_credit_hours for s in semesters)
        return total_points / total_credit_hours if total_credit_hours else 0.0

    @staticmethod
    def from_manual_entries(entries):
        """entries: list of (gpa, credit_hours) tuples."""
        total_points = sum(gpa * ch for gpa, ch in entries)
        total_credit_hours = sum(ch for _, ch in entries)
        return total_points / total_credit_hours if total_credit_hours else 0.0


def grade_label(gpa):
    if gpa >= 3.7:
        return "Excellent"
    elif gpa >= 3.3:
        return "Very Good"
    elif gpa >= 3.0:
        return "Good"
    elif gpa >= 2.0:
        return "Satisfactory"
    else:
        return "Needs Improvement"


# ----------------------------------------------------------------------------
# SESSION STATE
# ----------------------------------------------------------------------------
if "semesters" not in st.session_state:
    st.session_state.semesters = []  # list of Semester objects

if "page" not in st.session_state:
    st.session_state.page = "Home"

# ----------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🎓 GradeTrack")
    st.caption("SGPA & CGPA Calculator")
    st.markdown("---")
    page = st.radio(
        "Navigate",
        ["Home", "SGPA Calculator", "CGPA Calculator"],
        index=["Home", "SGPA Calculator", "CGPA Calculator"].index(st.session_state.page),
    )
    st.session_state.page = page
    st.markdown("---")
    st.caption(f"📚 Semesters saved this session: **{len(st.session_state.semesters)}**")
    st.caption("Built with Python OOP + Streamlit")

# ----------------------------------------------------------------------------
# HOME PAGE
# ----------------------------------------------------------------------------
if st.session_state.page == "Home":
    # ---- Hero banner ----
    st.markdown(
        """
        <div class="hero-wrap">
            <div class="hero-badge">Academic Tools</div>
            <div class="hero-title">Grade<span class="accent">Track</span></div>
            <div class="hero-subtitle">
                A clean, reliable way to calculate your Semester GPA and cumulative
                CGPA — built end-to-end with Python OOP and Streamlit.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ---- Stat strip ----
    saved = len(st.session_state.semesters)
    avg_gpa = (
        sum(s.gpa for s in st.session_state.semesters) / saved if saved else 0.0
    )
    total_ch = sum(s.total_credit_hours for s in st.session_state.semesters)

    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown(
            f"""<div class="stat-box"><div class="stat-value">{saved}</div>
            <div class="stat-label">Semesters Saved</div></div>""",
            unsafe_allow_html=True,
        )
    with s2:
        st.markdown(
            f"""<div class="stat-box"><div class="stat-value">{avg_gpa:.2f}</div>
            <div class="stat-label">Average GPA</div></div>""",
            unsafe_allow_html=True,
        )
    with s3:
        st.markdown(
            f"""<div class="stat-box"><div class="stat-value">{total_ch}</div>
            <div class="stat-label">Credit Hours Logged</div></div>""",
            unsafe_allow_html=True,
        )

    st.write("")

    # ---- Feature cards ----
    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown(
            """
            <div class="card">
                <div class="card-icon">📘</div>
                <h3>SGPA Calculator</h3>
                <p>Add your courses, grades, and credit hours for a single
                semester and instantly get an accurate Semester GPA.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        if st.button("Open SGPA Calculator →", use_container_width=True):
            st.session_state.page = "SGPA Calculator"
            st.rerun()

    with col2:
        st.markdown(
            """
            <div class="card">
                <div class="card-icon">📗</div>
                <h3>CGPA Calculator</h3>
                <p>Combine multiple semesters — pulled from the SGPA tool or
                entered manually — into one overall CGPA.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        if st.button("Open CGPA Calculator →", use_container_width=True):
            st.session_state.page = "CGPA Calculator"
            st.rerun()

    st.write("")
    st.markdown("---")
    st.markdown("#### How it works")
    st.markdown(
        """
        1. Use the **SGPA Calculator** to add each semester's courses and grades.
        2. Every semester you calculate is automatically saved for this session.
        3. Head to the **CGPA Calculator** to combine all saved semesters into
           your final CGPA — or enter GPAs manually if you already know them.
        """
    )

# ----------------------------------------------------------------------------
# SGPA CALCULATOR PAGE
# ----------------------------------------------------------------------------
elif st.session_state.page == "SGPA Calculator":
    st.markdown("## 📘 SGPA Calculator")
    st.caption("Enter your courses for one semester to calculate its GPA.")

    semester_name = st.text_input("Semester name", placeholder="e.g. Fall 2025")
    num_courses = st.number_input("Number of courses", min_value=1, max_value=15, value=5, step=1)

    st.markdown("#### Course Details")
    courses = []
    with st.form("sgpa_form"):
        for i in range(int(num_courses)):
            c1, c2, c3 = st.columns([2, 1.2, 1])
            with c1:
                subject = st.text_input(f"Subject {i + 1}", key=f"subject_{i}")
            with c2:
                grade = st.selectbox(
                    f"Grade {i + 1}", list(GRADE_SCALE.keys()), key=f"grade_{i}"
                )
            with c3:
                credit_hours = st.number_input(
                    f"Credit hrs {i + 1}", min_value=1, max_value=6, value=3, key=f"ch_{i}"
                )
            courses.append({"subject": subject, "grade": grade, "credit_hours": credit_hours})

        submitted = st.form_submit_button("Calculate SGPA", use_container_width=True)

    if submitted:
        if not semester_name.strip():
            st.error("Please enter a semester name.")
        elif any(not c["subject"].strip() for c in courses):
            st.error("Please fill in all subject names.")
        else:
            semester = Semester(semester_name, courses)
            st.session_state.semesters.append(semester)

            st.markdown(
                f"""
                <div class="metric-box">
                    <div class="metric-value">{semester.gpa:.2f}</div>
                    <div class="metric-label">{semester_name} — SGPA ({grade_label(semester.gpa)})</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.success(f"'{semester_name}' saved! You can now use it in the CGPA Calculator.")

    if st.session_state.semesters:
        st.markdown("---")
        st.markdown("#### Saved Semesters (this session)")
        for s in st.session_state.semesters:
            st.markdown(
                f"""
                <div class="semester-row">
                    <span>{s.name}</span>
                    <span><b>{s.gpa:.2f}</b> GPA · {s.total_credit_hours} credit hrs</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        if st.button("Clear saved semesters"):
            st.session_state.semesters = []
            st.rerun()

# ----------------------------------------------------------------------------
# CGPA CALCULATOR PAGE
# ----------------------------------------------------------------------------
elif st.session_state.page == "CGPA Calculator":
    st.markdown("## 📗 CGPA Calculator")
    st.caption("Combine your semesters into an overall CGPA.")

    mode = st.radio(
        "Choose an option",
        ["Use saved semesters from SGPA Calculator", "Enter GPA & credit hours manually"],
    )

    st.markdown("---")

    if mode == "Use saved semesters from SGPA Calculator":
        if not st.session_state.semesters:
            st.info("No semesters saved yet. Go to the SGPA Calculator first to add some.")
        else:
            st.markdown("#### Semesters included in this calculation")
            for s in st.session_state.semesters:
                st.markdown(
                    f"""
                    <div class="semester-row">
                        <span>{s.name}</span>
                        <span><b>{s.gpa:.2f}</b> GPA · {s.total_credit_hours} credit hrs</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            if st.button("Calculate CGPA", use_container_width=True):
                cgpa = CGPACalculator.from_semesters(st.session_state.semesters)
                st.markdown(
                    f"""
                    <div class="metric-box">
                        <div class="metric-value">{cgpa:.2f}</div>
                        <div class="metric-label">Overall CGPA ({grade_label(cgpa)})</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    else:
        num_semesters = st.number_input(
            "Number of semesters", min_value=1, max_value=12, value=2, step=1
        )
        entries = []
        with st.form("cgpa_manual_form"):
            for i in range(int(num_semesters)):
                c1, c2 = st.columns(2)
                with c1:
                    gpa = st.number_input(
                        f"GPA — Semester {i + 1}", min_value=0.0, max_value=4.0,
                        value=3.0, step=0.01, key=f"m_gpa_{i}",
                    )
                with c2:
                    ch = st.number_input(
                        f"Credit hours — Semester {i + 1}", min_value=1, max_value=30,
                        value=15, step=1, key=f"m_ch_{i}",
                    )
                entries.append((gpa, ch))
            submitted_manual = st.form_submit_button("Calculate CGPA", use_container_width=True)

        if submitted_manual:
            cgpa = CGPACalculator.from_manual_entries(entries)
            st.markdown(
                f"""
                <div class="metric-box">
                    <div class="metric-value">{cgpa:.2f}</div>
                    <div class="metric-label">Overall CGPA ({grade_label(cgpa)})</div>
                </div>
                """,
                unsafe_allow_html=True,
            )