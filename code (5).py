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

    /* Warm light sand/cream background */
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

    /* Hero header with warm terracotta accent */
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
