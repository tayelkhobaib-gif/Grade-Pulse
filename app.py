import streamlit as st

# Page setup
st.set_page_config(
    page_title="GradePulse | SGPA Calculator",
    page_icon="🎓",
    layout="centered"
)

# Custom HTML/CSS for dark gradient & glass-card styling
st.markdown("""
<style>
    /* Soft gradient page background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
        color: #f8fafc;
    }

    /* Hide default Streamlit menu, footer, and header */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Hero banner with subtle glow */
    .hero-box {
        background: linear-gradient(135deg, #4f46e5 0%, #06b6d4 100%);
        padding: 32px 24px;
        border-radius: 18px;
        color: #ffffff;
        text-align: center;
        margin-bottom: 28px;
        box-shadow: 0 12px 32px rgba(79, 70, 229, 0.35);
    }
    .hero-box h1 {
        margin: 0;
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.5px;
    }
    .hero-box p {
        margin: 8px 0 0 0;
        font-size: 1.05rem;
        opacity: 0.92;
    }

    /* Clean light text for labels and headings */
    label, .stMarkdown p, h2, h3 {
        color: #e2e8f0 !important;
    }

    /* Styled Calculate button with hover lift */
    div.stButton > button {
        background: linear-gradient(90deg, #6366f1 0%, #06b6d4 100%) !important;
        color: white !important;
        border: none !important;
        padding: 14px 24px !important;
        border-radius: 12px !important;
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.4px;
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
        transition: all 0.25s ease !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 26px rgba(6, 182, 212, 0.55) !important;
    }

    /* Glass result card */
    .result-card {
        background: rgba(30, 41, 59, 0.85);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(148, 163, 184, 0.25);
        border-top: 5px solid #06b6d4;
        padding: 28px;
        border-radius: 18px;
        margin-top: 24px;
        text-align: center;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.45);
        animation: fadeIn 0.5s ease-in-out;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .result-card .sgpa-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #94a3b8;
        margin-bottom: 6px;
    }
    .result-card .sgpa-score {
        font-size: 3.4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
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
        gap: 16px;
        margin-top: 18px;
        flex-wrap: wrap;
    }
    .stat-pill {
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.2);
        padding: 10px 18px;
        border-radius: 12px;
        min-width: 120px;
    }
    .stat-pill span {
        display: block;
        font-size: 0.78rem;
        color: #94a3b8;
    }
    .stat-pill strong {
        font-size: 1.15rem;
        color: #f8fafc;
    }

    /* Subtle divider */
    hr {
        border-color: rgba(148, 163, 184, 0.2) !important;
    }
</style>
""", unsafe_allow_html=True)

# Hero banner
st.markdown("""
<div class="hero-box">
    <h1>🎓 GradePulse</h1>
    <p>Interactive semester GPA calculator built with Python, HTML/CSS & Streamlit</p>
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

# Course count selector
num_courses = st.slider(
    "📚 How many courses do you have this semester?",
    min_value=1,
    max_value=10,
    value=5
)

st.markdown("---")
st.subheader("📝 Enter Your Courses")

total_points = 0.0
total_credits = 0.0

# Dynamic input rows
for i in range(1, num_courses + 1):
    col1, col2, col3 = st.columns([3, 1.4, 1.4])
    with col1:
        st.text_input(
            f"Course {i}",
            value=f"Course {i}",
            key=f"name_{i}",
            label_visibility="collapsed",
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

    total_points += GRADE_POINTS[grade] * credits
    total_credits += credits

st.markdown("<br>", unsafe_allow_html=True)

# Calculate button
if st.button("✨ Calculate My SGPA", use_container_width=True):
    sgpa = total_points / total_credits
    percentage = (sgpa / 4.0) * 100

    # Color-coded badge based on SGPA
    if sgpa >= 3.5:
        status = "Outstanding! Dean's List Territory 🌟"
        badge_color = "#10b981"  # Emerald green
    elif sgpa >= 3.0:
        status = "Great Job! Keep the Momentum 💪"
        badge_color = "#3b82f6"  # Bright blue
    elif sgpa >= 2.5:
        status = "Solid Effort — Push Higher Next Time 📚"
        badge_color = "#f59e0b"  # Amber
    else:
        status = "Keep Going — You Can Bounce Back 🔥"
        badge_color = "#ef4444"  # Coral red

    # Animated glass result card
    st.markdown(f"""
    <div class="result-card">
        <div class="sgpa-label">Your Semester GPA</div>
        <div class="sgpa-score">{sgpa:.2f} / 4.00</div>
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
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.progress(sgpa / 4.0)
