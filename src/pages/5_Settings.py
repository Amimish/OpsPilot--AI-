import streamlit as st

from ops_engine import process_tickets

# Page Styling

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #E2E8F0;
}

h1, h2, h3 {
    color: #F8FAFC;
}
</style>
""", unsafe_allow_html=True)

# Load Ticket Data

tickets, similarity_matrix = process_tickets()

# Page Heading

st.title("⚙️ Settings & Configuration")
st.subheader("OpsPilot AI System Control Centre")

st.markdown("---")

# Application Information

st.header("📱 Application Information")

st.write("**Application:** OpsPilot AI")

st.write("**Version:** 1.0.0")

st.write("**Purpose:** Intelligent Customer Support Operations")

st.write("**Framework:** Python + Streamlit")

# AI Engine Information

st.markdown("---")

st.header("🤖 AI Engine Information")

st.write("**Ticket Classification:** Rule-Based Classification")

st.write("**Priority Assignment:** Rule-Based Priority Engine")

st.write("**Similar Ticket Detection:** TF-IDF + Cosine Similarity")

st.write("**Recommendation Engine:** Automated Troubleshooting")

st.write("**Escalation Engine:** Priority-Based Escalation")

# Dataset Information

st.markdown("---")

st.header("📊 Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Records", len(tickets))

with col2:
    st.metric("Ticket Categories", tickets["predicted_category"].nunique())

st.write("**Data Source:** Local CSV Dataset")

st.write("**File:** data/tickets.csv")

# Dashboard Preferences

st.markdown("---")

st.header("🎨 Dashboard Preferences")

show_success = st.toggle(
    "Show Engine Connection Status",
    value=True
)

if show_success:
    st.success("OpsPilot AI Engine Connected Successfully!")
else:
    st.info("Engine connection message hidden.")

# System Status

st.markdown("---")

st.header("🔧 System Status")

st.success("Python Engine: Operational")

st.success("Ticket Processing: Operational")

st.success("Similarity Detection: Operational")

st.success("Dashboard: Operational")

st.caption("OpsPilot AI | Intelligent Customer Support Operations")
# About the Creator
# =====================================
# ABOUT THE CREATOR
# =====================================

st.markdown("---")

st.markdown("""
<style>

.creator-card {
    background: linear-gradient(135deg, #151F32, #0B1120);
    border: 1px solid #263650;
    border-radius: 18px;
    padding: 35px;
    margin: 15px 0 25px 0;
}

.creator-label {
    color: #38BDF8;
    font-size: 13px;
    letter-spacing: 3px;
    font-weight: bold;
}

.creator-name {
    color: #F8FAFC;
    font-size: 38px;
    font-weight: 800;
    margin-top: 12px;
}

.creator-role {
    color: #38BDF8;
    font-size: 17px;
    margin-top: 5px;
}

.creator-description {
    color: #CBD5E1;
    font-size: 15px;
    line-height: 1.8;
    margin-top: 20px;
}

.skill-card {
    background-color: #151F32;
    border: 1px solid #263650;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    color: #E2E8F0;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)


# Creator Profile
st.html("""
<div style="
    background: linear-gradient(135deg, #17243B 0%, #0B1120 70%);
    border: 1px solid #38BDF8;
    border-radius: 20px;
    padding: 40px;
    margin: 20px 0;
    box-shadow: 0 0 25px rgba(56,189,248,0.15);
">

    <div style="
        display: inline-block;
        background: rgba(56,189,248,0.12);
        color: #38BDF8;
        padding: 8px 16px;
        border-radius: 30px;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 2px;
    ">
        ⚡ PROJECT CREATOR
    </div>

    <h1 style="
        color: #F8FAFC;
        font-size: 42px;
        font-weight: 800;
        margin: 25px 0 5px 0;
    ">
        Nishit Mishra
    </h1>

    <h3 style="
        color: #38BDF8;
        font-size: 18px;
        font-weight: 500;
        margin-top: 5px;
    ">
        Python Developer | Aspiring AI/ML Engineer
    </h3>

    <div style="
        height: 3px;
        width: 65px;
        background: #38BDF8;
        border-radius: 5px;
        margin: 25px 0;
    "></div>

    <p style="
        color: #CBD5E1;
        font-size: 16px;
        line-height: 1.9;
        max-width: 750px;
    ">
        Passionate about technology, data science and building
        intelligent applications that solve real-world problems.
        Focused on exploring Python, Machine Learning and AI
        to transform ideas into practical solutions.
    </p>

    <div style="
        color: #64748B;
        font-size: 12px;
        letter-spacing: 2px;
        margin-top: 30px;
    ">
        DESIGNED & DEVELOPED BY NISHIT MISHRA
    </div>

</div>
""")
# Technical Skills

# =====================================
# INTERACTIVE TECHNOLOGY STACK
# =====================================

st.markdown("---")
st.markdown("### 💻 Technology Stack")

st.html("""
<style>

.tech-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin-top: 20px;
}

.tech-card {
    background: linear-gradient(145deg, #17243B, #0B1120);
    border: 1px solid #263650;
    border-radius: 14px;
    padding: 22px 10px;
    text-align: center;
    color: #E2E8F0;
    font-size: 15px;
    font-weight: 600;
    transition: all 0.3s ease;
    cursor: default;
}

.tech-card:hover {
    transform: translateY(-7px);
    border-color: #38BDF8;
    box-shadow: 0 0 20px rgba(56,189,248,0.35);
    color: #38BDF8;
}

@media (max-width: 650px) {
    .tech-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

</style>

<div class="tech-grid">

    <div class="tech-card">🐍 Python</div>
    <div class="tech-card">🐼 Pandas</div>
    <div class="tech-card">⚙️ Scikit-learn</div>
    <div class="tech-card">🚀 Streamlit</div>

    <div class="tech-card">🤖 Machine Learning</div>
    <div class="tech-card">🧠 NLP</div>
    <div class="tech-card">🌐 HTML</div>
    <div class="tech-card">🎨 CSS</div>

</div>
""")

# Project Inspiration

st.markdown("---")

st.markdown("### 💡 Why I Built OpsPilot AI")

st.write("""
OpsPilot AI was inspired by challenges I personally encountered
while managing client tickets, categorising issues and assigning
priorities.

I decided to build a solution that makes these operational
processes smarter and more efficient.
""")


# Professional Objective

st.markdown("### 🎯 My Focus")

st.write("""
Exploring how Python, Machine Learning and intelligent automation
can improve business operations and solve practical challenges.
""")


# Professional Links

st.markdown("---")

st.markdown("### 🌐 Let's Connect")

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "🔗 LinkedIn Profile",
        "https://www.linkedin.com/in/nishit-mishra-811914237/",
        use_container_width=True
    )

with col2:
    st.link_button(
        "💻 GitHub Profile",
        "https://github.com/NIshittMishra",
        use_container_width=True
    )


# Creator Footer

st.markdown("---")

st.markdown(
    "<center style='color:#64748B;'>"
    "Designed & Developed by Nishit Mishra"
    "<br>OpsPilot AI | 2026"
    "</center>",
    unsafe_allow_html=True
)