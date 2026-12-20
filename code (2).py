import streamlit as st
from datetime import date

# Page setup
st.set_page_config(
    page_title="GradePulse | GPA & CGPA Calculator",
    page_icon="🎓",
    layout="centered"
)

# Force clean light theme everywhere (Royal Blue & Soft Slate)
st.markdown("""
<style>
    /* Soft light background */
    .stApp {
        background: #f8fafc !important;
        color: #0f172a !important;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Hero banner - clean Royal Blue gradient */
    .hero-box {
        background: linear-gradient(135deg, #1d4ed8 0%, #3b82f6 100%);
        padding: 32px 24px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 26px;
        box-shadow: 0 10px 26px rgba(29, 78, 216, 0.22);
    }
    .hero-box h1 {
        color: #ffffff !important;
        margin: 0;
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.5px;
    }
    .hero-box p {
        color: #e0e7ff !important;
        margin: 8px 0 0 0;
        font-size: 1.05rem;
        font-weight: 400 !important;
    }

    /* Crisp dark text for labels and headings */
    label, .stMarkdown p, h2, h3 {
        color: #1e293b !important;
        font-weight: 600 !important;
    }

    /* Force ALL input boxes, dropdowns, and number fields to be crisp WHITE */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"],
    div[data-testid="stNumberInput"] div {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
        border-radius: 10px !important;
    }
    input, select, textarea {
        background-color: #ffffff !important;
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
    }
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        color: #0f172a !important;
    }
    div[data-baseweb="select"] svg,
    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {
        color: #334155 !important;
        fill: #334155 !important;
        background-color: #ffffff !important;
    }

    /* Primary Royal Blue buttons */
    div.stButton > button, div.stDownloadButton > button {
        background: linear-gradient(90deg, #1d4ed8 0%, #2563eb 100%) !important;
        color: #ffffff !important;
        border: none !important;
        padding: 13px 24px !important;
        border-radius: 12px !important;
        font-size: 1.02rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.3px;
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.25);
        transition: all 0.2s ease !important;
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 24px rgba(29, 78, 216, 0.35) !important;
    }

    /* White result card with blue top accent */
    .result-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-top: 6px solid #2563eb;
        padding: 28px 24px;
        border-radius: 18px;
        margin-top: 20px;
        text-align: center;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
        animation: fadeIn 0.45s ease-in-out;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .result-card .gpa-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #64748b;
        margin-bottom: 6px;
        font-weight: 600;
    }
    .result-card .gpa-score {
        font-size: 3.3rem;
        font-weight: 800;
        color: #1d4ed8;
        margin: 0;
        line-height: 1.1;
    }
    .result-card .status-badge {
        display: inline-block;
        margin-top: 14px;
        padding: 8px 18px;
        border-radius: 999px;
        font-size: 0.95rem;
        font-weight: 600;
        color: #ffffff;
    }

    /* Mini stat pills */
    .stat-row {
        display: flex;
        justify-content: center;
        gap: 14px;
        margin-top: 20px;
        flex-wrap: wrap;
    }
    .stat-pill {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        padding: 12px 18px;
        border-radius: 12px;
        min-width: 120px;
    }
    .stat-pill span {
        display: block;
        font-size: 0.78rem;
        color: #64748b;
        font-weight: 500;
    }
    .stat-pill strong {
        font-size: 1.15rem;
        color: #0f172a;
    }

    /* Insight boxes */
    .insight-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 5px solid #2563eb;
        padding: 14px 18px;
        border-radius: 12px;
        margin-top: 14px;
        color: #1e293b;
        font-size: 0.96rem;
    }

    hr {
        border-color: #e2e8f0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Hero banner
st.markdown("""
<div class="hero-box">
    <h1>🎓 GradePulse</h1>
    <p>Interactive GPA & CGPA calculator built with Python, HTML/CSS & Streamlit</p>
</div>
""", unsafe_allow_html=True)

# Standard 4.0 grade-to-point mapping
GRADE_POINTS = {
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D+": 1.3,
    "D": 1.0,
    "F": 0.0,
}

# Top settings: number of courses & target GPA
col_a, col_b = st.columns(2)
with col_a:
    num_courses = st.selectbox(
        "📚 How many courses this semester?",
        options=list(range(1, 11)),
        index=4
    )
with col_b:
    target_gpa = st.number_input(
        "🎯 Target GPA (optional goal)",
        min_value=0.0,
        max_value=4.0,
        value=3.50,
        step=0.05
    )

# Optional CGPA toggle
include_cgpa = st.checkbox("➕ Also calculate my updated CGPA (for 2nd semester & above)")
prev_cgpa = 0.0
prev_credits = 0
if include_cgpa:
    c1, c2 = st.columns(2)
    with c1:
        prev_cgpa = st.number_input("Previous CGPA", min_value=0.0, max_value=4.0, value=3.20, step=0.01)
    with c2:
        prev_credits = st.number_input("Completed Credit Hours", min_value=0, max_value=200, value=16, step=1)

st.markdown("---")
st.subheader("📝 Enter Your Courses")

courses_data = []
total_points = 0.0
total_credits = 0.0
grade_counts = {}

# Dynamic input rows with aligned labels
for i in range(1, num_courses + 1):
    col1, col2, col3 = st.columns([3, 1.4, 1.4])
    with col1:
        course_name = st.text_input(
            "Course Name",
            value=f"Course {i}",
            key=f"name_{i}",
            placeholder=f"Course {i} name"
        )
    with col2:
        credits = st.number_input(
            "Credits",
            min_value=1,
            max_value=5,
            value=3,
            step=1,
            key=f"cred_{i}"
        )
    with col3:
        grade = st.selectbox(
            "Grade",
            list(GRADE_POINTS.keys()),
            index=0,
            key=f"grade_{i}"
        )

    gp = GRADE_POINTS[grade]
    total_points += gp * credits
    total_credits += credits
    grade_counts[grade] = grade_counts.get(grade, 0) + 1
    courses_data.append({
        "name": course_name.strip() or f"Course {i}",
        "credits": credits,
        "grade": grade,
        "points": gp
    })

st.markdown("<br>", unsafe_allow_html=True)

# Calculate button
if st.button("Calculate My Results", use_container_width=True):
    gpa = total_points / total_credits
    percentage = (gpa / 4.0) * 100

    # Status badge
    if gpa >= 3.5:
        status = "Outstanding! Dean's List Territory 🌟"
        badge_color = "#1d4ed8"
    elif gpa >= 3.0:
        status = "Great Job! Keep the Momentum 💪"
        badge_color = "#0284c7"
    elif gpa >= 2.5:
        status = "Solid Effort — Push Higher Next Time 📚"
        badge_color = "#d97706"
    else:
        status = "Keep Going — You Can Bounce Back 🔥"
        badge_color = "#dc2626"

    # Optional CGPA calculation
    cgpa_html = ""
    updated_cgpa = None
    if include_cgpa and prev_credits > 0:
        total_all_points = (prev_cgpa * prev_credits) + total_points
        total_all_credits = prev_credits + total_credits
        updated_cgpa = total_all_points / total_all_credits
        cgpa_html = f"""
            <div class="stat-pill">
                <span>Updated CGPA</span>
                <strong>{updated_cgpa:.2f}</strong>
            </div>
        """

    # Main result card
    st.markdown(f"""
    <div class="result-card">
        <div class="gpa-label">Your Semester GPA</div>
        <div class="gpa-score">{gpa:.2f} / 4.00</div>
        <div class="status-badge" style="background-color: {badge_color};">{status}</div>
        <div class="stat-row">
            <div class="stat-pill">
                <span>Total Credits</span>
                <strong>{int(total_credits)}</strong>
            </div>
            <div class="stat-pill">
                <span>Quality Points</span>
                <strong>{total_points:.1f}</strong>
            </div>
            <div class="stat-pill">
                <span>Performance</span>
                <strong>{percentage:.0f}%</strong>
            </div>
            {cgpa_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.progress(gpa / 4.0)

    # Target GPA Checker
    diff = gpa - target_gpa
    if diff >= 0:
        st.markdown(
            f'<div class="insight-box">🎯 <strong>Target Achieved!</strong> You beat your goal of <strong>{target_gpa:.2f}</strong> by <strong>+{diff:.2f}</strong> points.</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="insight-box">🎯 <strong>Target Check:</strong> You are <strong>{abs(diff):.2f}</strong> points away from your goal of <strong>{target_gpa:.2f}</strong>.</div>',
            unsafe_allow_html=True
        )

    # Strongest & Weakest Course Insight
    best_course = max(courses_data, key=lambda x: x["points"])
    worst_course = min(courses_data, key=lambda x: x["points"])
    if best_course["points"] != worst_course["points"]:
        st.markdown(
            f'<div class="insight-box">📌 <strong>Course Insight:</strong> Strongest in <strong>{best_course["name"]} ({best_course["grade"]})</strong> &nbsp;|&nbsp; Focus more on <strong>{worst_course["name"]} ({worst_course["grade"]})</strong> next term.</div>',
            unsafe_allow_html=True
        )

    # Live Grade Distribution Chart
    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("📊 Grade Distribution")
    ordered_grades = [g for g in GRADE_POINTS.keys() if g in grade_counts]
    chart_data = {g: grade_counts[g] for g in ordered_grades}
    st.bar_chart(chart_data, color="#2563eb")

    # Build Downloadable Report (.txt)
    report_lines = [
        "====================================",
        "  GRADEPULSE - SEMESTER GPA REPORT  ",
        "====================================",
        f"Date: {date.today().strftime('%B %d, %Y')}",
        "",
        "Courses:",
    ]
    for c in courses_data:
        report_lines.append(f"- {c['name']} | {c['credits']} Cr | Grade: {c['grade']} ({c['points']:.1f})")
    report_lines.extend([
        "",
        f"Total Credit Hours: {int(total_credits)}",
        f"Total Quality Points: {total_points:.1f}",
        f"GPA: {gpa:.2f} / 4.00",
        f"Target GPA: {target_gpa:.2f}",
    ])
    if updated_cgpa is not None:
        report_lines.append(f"Updated CGPA: {updated_cgpa:.2f} / 4.00")
    report_lines.append(f"Status: {status}")
    report_lines.append("====================================")

    report_text = "\n".join(report_lines)

    st.download_button(
        label="📥 Download GPA Report (.txt)",
        data=report_text,
        file_name="gradepulse_report.txt",
        mime="text/plain",
        use_container_width=True
    )
