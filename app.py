import streamlit as st
from datetime import date

# Page setup
st.set_page_config(
    page_title="GradePulse | GPA & CGPA Calculator",
    page_icon="🎓",
    layout="centered"
)

# Warm Sand Background + Terracotta Accent Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background: #faf7f2 !important;
        color: #1c1917 !important;
    }

    .block-container {
        max-width: 780px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .hero-box {
        background: #ffffff;
        border: 1px solid #e7e5e4;
        border-top: 5px solid #c2410c;
        padding: 32px 28px;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 4px 16px rgba(28, 25, 23, 0.05);
    }
    .hero-box .badge {
        display: inline-block;
        background: #fff7ed;
        color: #c2410c;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        padding: 5px 12px;
        border-radius: 999px;
        margin-bottom: 10px;
        border: 1px solid #fed7aa;
    }
    .hero-box h1 {
        color: #1c1917 !important;
        margin: 0;
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.6px;
    }
    .hero-box p {
        color: #57534e !important;
        margin: 8px 0 0 0;
        font-size: 1rem;
        font-weight: 400 !important;
    }

    label, .stMarkdown p, h2, h3 {
        color: #292524 !important;
        font-weight: 600 !important;
    }
    h3 {
        font-size: 1.15rem !important;
        margin-top: 0.5rem !important;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"],
    div[data-testid="stNumberInput"] div {
        background-color: #ffffff !important;
        color: #1c1917 !important;
        border-color: #d6d3d1 !important;
        border-radius: 10px !important;
    }
    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {
        border-color: #c2410c !important;
        box-shadow: 0 0 0 2px rgba(194, 65, 12, 0.14) !important;
    }
    input, select, textarea {
        background-color: #ffffff !important;
        color: #1c1917 !important;
        -webkit-text-fill-color: #1c1917 !important;
    }
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        color: #1c1917 !important;
    }
    div[data-baseweb="select"] svg,
    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {
        color: #57534e !important;
        fill: #57534e !important;
        background-color: #ffffff !important;
    }

    div[data-testid="stCheckbox"] label span {
        color: #44403c !important;
        font-weight: 500 !important;
    }

    div.stButton > button, div.stDownloadButton > button {
        background: #c2410c !important;
        color: #ffffff !important;
        border: none !important;
        padding: 14px 24px !important;
        border-radius: 12px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.2px;
        box-shadow: 0 4px 14px rgba(194, 65, 12, 0.24);
        transition: all 0.18s ease !important;
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        background: #9a3412 !important;
        transform: translateY(-1px);
        box-shadow: 0 8px 20px rgba(154, 52, 18, 0.30) !important;
    }

    .result-card {
        background: #ffffff;
        border: 1px solid #e7e5e4;
        border-top: 5px solid #c2410c;
        padding: 32px 24px;
        border-radius: 16px;
        margin-top: 24px;
        text-align: center;
        box-shadow: 0 8px 28px rgba(28, 25, 23, 0.06);
        animation: fadeIn 0.4s ease-out;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .result-card .gpa-label {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1.8px;
        color: #78716c;
        margin-bottom: 6px;
        font-weight: 700;
    }
    .result-card .gpa-score {
        font-size: 3.5rem;
        font-weight: 800;
        color: #1c1917;
        margin: 0;
        line-height: 1.1;
        letter-spacing: -1px;
    }
    .result-card .gpa-score span {
        font-size: 1.5rem;
        color: #a8a29e;
        font-weight: 600;
    }
    .result-card .status-badge {
        display: inline-block;
        margin-top: 14px;
        padding: 7px 18px;
        border-radius: 999px;
        font-size: 0.9rem;
        font-weight: 600;
        color: #ffffff;
    }

    .stat-row {
        display: flex;
        justify-content: center;
        gap: 12px;
        margin-top: 22px;
        flex-wrap: wrap;
    }
    .stat-pill {
        background: #faf7f2;
        border: 1px solid #e7e5e4;
        padding: 12px 18px;
        border-radius: 12px;
        min-width: 122px;
    }
    .stat-pill span {
        display: block;
        font-size: 0.76rem;
        color: #78716c;
        font-weight: 500;
        margin-bottom: 2px;
    }
    .stat-pill strong {
        font-size: 1.15rem;
        color: #1c1917;
        font-weight: 700;
    }

    .insight-box {
        background: #ffffff;
        border: 1px solid #e7e5e4;
        border-left: 4px solid #c2410c;
        padding: 14px 18px;
        border-radius: 10px;
        margin-top: 12px;
        color: #44403c;
        font-size: 0.95rem;
        box-shadow: 0 2px 8px rgba(28, 25, 23, 0.03);
    }

    hr {
        border-color: #d6d3d1 !important;
        margin: 1.5rem 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Hero Header
st.markdown(
    '<div class="hero-box">'
    '<div class="badge">Academic Utility</div>'
    '<h1>🎓 GradePulse</h1>'
    '<p>Interactive GPA & CGPA Calculator built with Python, HTML/CSS & Streamlit</p>'
    '</div>',
    unsafe_allow_html=True
)

# Standard 4.0 grade-to-point scale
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

# Settings Row
col_a, col_b = st.columns(2)
with col_a:
    num_courses = st.selectbox(
        "Number of Courses",
        options=list(range(1, 11)),
        index=4
    )
with col_b:
    target_gpa = st.number_input(
        "Target GPA (Optional Goal)",
        min_value=0.0,
        max_value=4.0,
        value=3.50,
        step=0.05
    )

# Optional CGPA Toggle
include_cgpa = st.checkbox("Also calculate my updated CGPA (for 2nd semester & above)")
prev_cgpa = 0.0
prev_credits = 0
if include_cgpa:
    c1, c2 = st.columns(2)
    with c1:
        prev_cgpa = st.number_input("Previous CGPA", min_value=0.0, max_value=4.0, value=3.20, step=0.01)
    with c2:
        prev_credits = st.number_input("Completed Credit Hours", min_value=0, max_value=200, value=16, step=1)

st.markdown("---")
st.subheader("Enter Your Courses")

courses_data = []
total_points = 0.0
total_credits = 0.0
grade_counts = {}

# Dynamic course rows
for i in range(1, num_courses + 1):
    col1, col2, col3 = st.columns([3, 1.3, 1.3])
    with col1:
        course_name = st.text_input(
            "Course Name",
            value=f"Course {i}",
            key=f"name_{i}",
            placeholder=f"e.g., Calculus {i}"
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

# Calculate Button
if st.button("Calculate My Results", use_container_width=True):
    gpa = total_points / total_credits
    percentage = (gpa / 4.0) * 100

    if gpa >= 3.5:
        status = "Outstanding — Dean's List Territory"
        badge_color = "#15803d"
    elif gpa >= 3.0:
        status = "Great Job — Keep Up the Momentum"
        badge_color = "#c2410c"
    elif gpa >= 2.5:
        status = "Solid Effort — Room to Climb"
        badge_color = "#d97706"
    else:
        status = "Keep Pushing — You Can Bounce Back"
        badge_color = "#dc2626"

    cgpa_html = ""
    updated_cgpa = None
    if include_cgpa and prev_credits > 0:
        total_all_points = (prev_cgpa * prev_credits) + total_points
        total_all_credits = prev_credits + total_credits
        updated_cgpa = total_all_points / total_all_credits
        cgpa_html = (
            '<div class="stat-pill">'
            '<span>Updated CGPA</span>'
            f'<strong>{updated_cgpa:.2f}</strong>'
            '</div>'
        )

    result_html = (
        '<div class="result-card">'
        '<div class="gpa-label">Your Semester GPA</div>'
        f'<div class="gpa-score">{gpa:.2f} <span>/ 4.00</span></div>'
        f'<div class="status-badge" style="background-color: {badge_color};">{status}</div>'
        '<div class="stat-row">'
        f'<div class="stat-pill"><span>Total Credits</span><strong>{int(total_credits)}</strong></div>'
        f'<div class="stat-pill"><span>Quality Points</span><strong>{total_points:.1f}</strong></div>'
        f'<div class="stat-pill"><span>Performance</span><strong>{percentage:.0f}%</strong></div>'
        f'{cgpa_html}'
        '</div>'
        '</div>'
    )
    st.markdown(result_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.progress(gpa / 4.0)

    diff = gpa - target_gpa
    if diff >= 0:
        st.markdown(
            f'<div class="insight-box">🎯 <strong>Target Achieved:</strong> You exceeded your goal of <strong>{target_gpa:.2f}</strong> by <strong>+{diff:.2f}</strong> points.</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="insight-box">🎯 <strong>Target Check:</strong> You are <strong>{abs(diff):.2f}</strong> points below your goal of <strong>{target_gpa:.2f}</strong>.</div>',
            unsafe_allow_html=True
        )

    best_course = max(courses_data, key=lambda x: x["points"])
    worst_course = min(courses_data, key=lambda x: x["points"])
    if best_course["points"] != worst_course["points"]:
        st.markdown(
            f'<div class="insight-box">📌 <strong>Course Insight:</strong> Strongest in <strong>{best_course["name"]} ({best_course["grade"]})</strong> &nbsp;•&nbsp; Prioritize <strong>{worst_course["name"]} ({worst_course["grade"]})</strong> next semester.</div>',
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("Grade Distribution")
    ordered_grades = [g for g in GRADE_POINTS.keys() if g in grade_counts]
    chart_data = {g: grade_counts[g] for g in ordered_grades}
    st.bar_chart(chart_data, color="#c2410c")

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

    st.download_button(
        label="📥 Download GPA Report (.txt)",
        data="\n".join(report_lines),
        file_name="gradepulse_report.txt",
        mime="text/plain",
        use_container_width=True
    )

