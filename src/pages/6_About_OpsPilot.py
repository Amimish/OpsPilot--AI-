import streamlit as st

# =====================================
# OPSPILOT AI - ABOUT PAGE
# =====================================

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


# =====================================
# HERO SECTION
# =====================================

st.html("""
<div style="
    background: linear-gradient(135deg, #17243B, #0B1120);
    border: 1px solid #263650;
    border-radius: 20px;
    padding: 45px;
    margin: 20px 0;
    box-shadow: 0 0 25px rgba(56,189,248,0.12);
">

    <div style="
        color: #38BDF8;
        font-size: 13px;
        font-weight: bold;
        letter-spacing: 3px;
    ">
        INTELLIGENT OPERATIONS PLATFORM
    </div>

    <h1 style="
        color: #F8FAFC;
        font-size: 42px;
        margin-top: 20px;
    ">
        Meet OpsPilot AI
    </h1>

    <h3 style="
        color: #38BDF8;
        font-weight: 500;
    ">
        Intelligent Client Operations Platform
    </h3>

    <p style="
        color: #CBD5E1;
        font-size: 16px;
        line-height: 1.9;
        max-width: 850px;
    ">
        OpsPilot AI is a Python-powered operations platform
        designed to simplify client ticket management through
        intelligent classification, priority assignment,
        issue analysis and escalation management.
    </p>

    <div style="
        margin-top: 30px;
        color: #64748B;
        font-size: 12px;
        letter-spacing: 2px;
    ">
        BUILT WITH PYTHON • NLP • STREAMLIT
    </div>

</div>
""")
# =====================================
# PROBLEM & SOLUTION
# =====================================

st.markdown("---")

st.markdown("## 💡 The Problem We Solve")

st.html("""
<div style="
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
    margin: 20px 0;
">

    <div style="
        background: linear-gradient(145deg, #291B2A, #151F32);
        border: 1px solid #7F1D1D;
        border-radius: 16px;
        padding: 28px;
    ">
        <h3 style="color: #F87171;">⚠️ The Challenge</h3>

        <p style="color: #CBD5E1; line-height: 1.8;">
            Managing large volumes of client tickets can become
            difficult when issues need to be manually categorised,
            prioritised and escalated.
        </p>

        <ul style="color: #CBD5E1; line-height: 2;">
            <li>Time-consuming ticket classification</li>
            <li>Inconsistent priority assignment</li>
            <li>Difficulty identifying urgent issues</li>
            <li>Manual escalation workflows</li>
        </ul>
    </div>

    <div style="
        background: linear-gradient(145deg, #102C35, #151F32);
        border: 1px solid #0E7490;
        border-radius: 16px;
        padding: 28px;
    ">
        <h3 style="color: #38BDF8;">🚀 The Solution</h3>

        <p style="color: #CBD5E1; line-height: 1.8;">
            OpsPilot AI introduces an intelligent workflow
            that helps streamline ticket operations using
            Python, NLP and automated decision rules.
        </p>

        <ul style="color: #CBD5E1; line-height: 2;">
            <li>Automated ticket categorisation</li>
            <li>Rule-based priority assignment</li>
            <li>Intelligent escalation identification</li>
            <li>Recommended troubleshooting actions</li>
        </ul>
    </div>

</div>
""")
# =====================================
# HOW THE ENGINE WORKS
# =====================================

st.markdown("---")

st.markdown("## 🧠 Inside the OpsPilot AI Engine")

st.write(
    "Every incoming ticket passes through a processing "
    "pipeline designed to support faster operational decisions."
)

st.html("""
<div style="
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
    margin: 25px 0;
">

    <div style="background:#151F32; border:1px solid #263650;
    border-radius:15px; padding:22px; text-align:center;">
        <div style="font-size:30px;">📩</div>
        <h3 style="color:#38BDF8;">01. Input</h3>
        <p style="color:#CBD5E1;">Customer complaint enters the system.</p>
    </div>

    <div style="background:#151F32; border:1px solid #263650;
    border-radius:15px; padding:22px; text-align:center;">
        <div style="font-size:30px;">🔍</div>
        <h3 style="color:#38BDF8;">02. Classification</h3>
        <p style="color:#CBD5E1;">Python rules identify the ticket category.</p>
    </div>

    <div style="background:#151F32; border:1px solid #263650;
    border-radius:15px; padding:22px; text-align:center;">
        <div style="font-size:30px;">⚡</div>
        <h3 style="color:#38BDF8;">03. Priority</h3>
        <p style="color:#CBD5E1;">Rules assign a priority level.</p>
    </div>

    <div style="background:#151F32; border:1px solid #263650;
    border-radius:15px; padding:22px; text-align:center;">
        <div style="font-size:30px;">🚨</div>
        <h3 style="color:#38BDF8;">04. Escalation</h3>
        <p style="color:#CBD5E1;">Urgent tickets are identified for escalation.</p>
    </div>

    <div style="background:#151F32; border:1px solid #263650;
    border-radius:15px; padding:22px; text-align:center;">
        <div style="font-size:30px;">💡</div>
        <h3 style="color:#38BDF8;">05. Recommendations</h3>
        <p style="color:#CBD5E1;">Suggested troubleshooting actions are generated.</p>
    </div>

    <div style="background:#151F32; border:1px solid #263650;
    border-radius:15px; padding:22px; text-align:center;">
        <div style="font-size:30px;">📊</div>
        <h3 style="color:#38BDF8;">06. Insights</h3>
        <p style="color:#CBD5E1;">Processed tickets feed analytics and monitoring.</p>
    </div>

</div>
""")
# =====================================
# CORE CAPABILITIES
# =====================================

st.markdown("---")

st.markdown("## 🚀 Core Capabilities")

st.write(
    "OpsPilot AI brings together multiple operational tools "
    "to simplify ticket management and improve decision-making."
)

st.html("""
<style>

.capability-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    margin-top: 25px;
}

.capability-card {
    background: linear-gradient(145deg, #17243B, #0B1120);
    border: 1px solid #263650;
    border-radius: 16px;
    padding: 25px;
    min-height: 180px;
    transition: all 0.3s ease;
    cursor: default;
}

.capability-card:hover {
    transform: translateY(-7px);
    border-color: #38BDF8;
    box-shadow: 0 0 22px rgba(56,189,248,0.3);
}

.capability-card h3 {
    color: #38BDF8;
    font-size: 19px;
}

.capability-card p {
    color: #CBD5E1;
    font-size: 14px;
    line-height: 1.8;
}

</style>

<div class="capability-grid">

    <div class="capability-card">
        <h3>🎫 Ticket Intelligence</h3>
        <p>Processes incoming complaints and automatically identifies their categories.</p>
    </div>

    <div class="capability-card">
        <h3>⚡ Priority Detection</h3>
        <p>Assigns Critical, High, Medium and Low priorities using predefined rules.</p>
    </div>

    <div class="capability-card">
        <h3>🚨 Escalation Management</h3>
        <p>Identifies urgent tickets and generates escalation summaries.</p>
    </div>

    <div class="capability-card">
        <h3>🔍 Ticket Similarity</h3>
        <p>Uses TF-IDF and cosine similarity to identify related customer complaints.</p>
    </div>

    <div class="capability-card">
        <h3>💡 Solution Recommendations</h3>
        <p>Provides category-based troubleshooting suggestions for incoming tickets.</p>
    </div>

    <div class="capability-card">
        <h3>📊 Operational Analytics</h3>
        <p>Displays ticket distribution, priority breakdowns and escalation metrics.</p>
    </div>

</div>
""")
# =====================================
# FUTURE ROADMAP
# =====================================

st.markdown("---")

st.markdown("## 🔮 Future Development Roadmap")

st.write(
    "OpsPilot AI is designed to evolve into a more advanced "
    "intelligent operations platform."
)

st.html("""
<style>

.roadmap-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 18px;
    margin-top: 25px;
}

.roadmap-card {
    background: linear-gradient(145deg, #17243B, #0B1120);
    border: 1px solid #263650;
    border-radius: 16px;
    padding: 25px;
    transition: all 0.3s ease;
}

.roadmap-card:hover {
    transform: translateY(-6px);
    border-color: #38BDF8;
    box-shadow: 0 0 20px rgba(56,189,248,0.25);
}

.roadmap-card h3 {
    color: #38BDF8;
}

.roadmap-card p {
    color: #CBD5E1;
    line-height: 1.8;
}

.roadmap-status {
    color: #FBBF24;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 2px;
}

</style>

<div class="roadmap-grid">

    <div class="roadmap-card">
        <div class="roadmap-status">PLANNED ENHANCEMENT</div>
        <h3>🧠 Machine Learning Classification</h3>
        <p>Develop trained machine learning models to classify incoming tickets using historical complaint data.</p>
    </div>

    <div class="roadmap-card">
        <div class="roadmap-status">PLANNED ENHANCEMENT</div>
        <h3>🤖 LLM Integration</h3>
        <p>Integrate Large Language Models to generate contextual responses and more advanced recommendations.</p>
    </div>

    <div class="roadmap-card">
        <div class="roadmap-status">PLANNED ENHANCEMENT</div>
        <h3>💬 AI-Powered Ticket Assistant</h3>
        <p>Enable natural-language interaction with ticket information and operational data.</p>
    </div>

    <div class="roadmap-card">
        <div class="roadmap-status">PLANNED ENHANCEMENT</div>
        <h3>📈 Advanced Analytics</h3>
        <p>Introduce deeper trend analysis, predictive insights and operational performance monitoring.</p>
    </div>

</div>
""")
# =====================================
# SCALABILITY & ENTERPRISE VISION
# =====================================

st.markdown("---")

st.markdown("## 🌐 Built to Scale")

st.write(
    "OpsPilot AI begins as a lightweight Python application "
    "with a vision of becoming a scalable enterprise operations platform."
)

st.html("""
<style>

.scale-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    margin-top: 25px;
}

.scale-card {
    background: linear-gradient(145deg, #17243B, #0B1120);
    border: 1px solid #263650;
    border-radius: 16px;
    padding: 25px;
    transition: all 0.3s ease;
}

.scale-card:hover {
    transform: translateY(-7px);
    border-color: #38BDF8;
    box-shadow: 0 0 22px rgba(56,189,248,0.25);
}

.scale-card h3 {
    color: #38BDF8;
}

.scale-card p {
    color: #CBD5E1;
    line-height: 1.8;
}

.scale-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
}

</style>

<div class="scale-grid">

    <div class="scale-card">
        <div class="scale-label">01 • DATA INFRASTRUCTURE</div>
        <h3>🗄️ Cloud Database</h3>
        <p>Move beyond CSV files by integrating PostgreSQL and cloud-based data storage to manage large ticket volumes.</p>
    </div>

    <div class="scale-card">
        <div class="scale-label">02 • BACKEND</div>
        <h3>⚙️ Scalable APIs</h3>
        <p>Introduce FastAPI-based backend services to connect ticket processing, business logic and external applications.</p>
    </div>

    <div class="scale-card">
        <div class="scale-label">03 • AI INFRASTRUCTURE</div>
        <h3>🧠 Advanced AI</h3>
        <p>Integrate trained ML models, LLMs and semantic search to improve ticket understanding and recommendations.</p>
    </div>

    <div class="scale-card">
        <div class="scale-label">04 • AUTOMATION</div>
        <h3>🔄 Workflow Automation</h3>
        <p>Automate ticket routing, notifications, escalation workflows and repetitive operational tasks.</p>
    </div>

    <div class="scale-card">
        <div class="scale-label">05 • USER EXPERIENCE</div>
        <h3>👥 Enterprise Access</h3>
        <p>Introduce authentication, role-based permissions and department-level access for multiple teams.</p>
    </div>

    <div class="scale-card">
        <div class="scale-label">06 • DEPLOYMENT</div>
        <h3>☁️ Cloud Deployment</h3>
        <p>Deploy the platform using cloud infrastructure with monitoring, security and scalable application hosting.</p>
    </div>

</div>
""")
# =====================================
# PROJECT IMPACT
# =====================================

st.markdown("---")

st.markdown("## 📊 Business Value & Project Impact")

st.write(
    "OpsPilot AI demonstrates how Python, NLP and automation "
    "can support more efficient customer support operations."
)

impact1, impact2 = st.columns(2)

with impact1:
    st.info(
        "**Operational Efficiency**\n\n"
        "Reduces repetitive manual work through automated "
        "ticket classification and processing."
    )

    st.info(
        "**Faster Issue Identification**\n\n"
        "Highlights high-priority complaints and potential "
        "escalation requirements."
    )

with impact2:
    st.info(
        "**Consistent Decision Support**\n\n"
        "Applies predefined business rules to support "
        "consistent ticket prioritisation."
    )

    st.info(
        "**Operational Visibility**\n\n"
        "Provides dashboards and analytics to help teams "
        "understand their ticket workloads."
    )
    # =====================================
# CURRENT PROJECT STATUS
# =====================================

st.markdown("---")

st.markdown("## ✅ What Works Today")

st.write(
    "The current version of OpsPilot AI includes the following "
    "working components and operational features."
)

st.html("""
<style>

.status-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    margin-top: 25px;
}

.status-card {
    background: linear-gradient(145deg, #17243B, #0B1120);
    border: 1px solid #166534;
    border-radius: 14px;
    padding: 20px;
    transition: 0.3s ease;
}

.status-card:hover {
    transform: translateY(-5px);
    border-color: #38BDF8;
    box-shadow: 0 0 18px rgba(56,189,248,0.2);
}

.status-card h3 {
    color: #4ADE80;
    font-size: 17px;
}

.status-card p {
    color: #CBD5E1;
    line-height: 1.7;
}

</style>

<div class="status-grid">

    <div class="status-card">
        <h3>✓ Ticket Processing</h3>
        <p>Loads customer complaints from a CSV dataset and processes them using Python.</p>
    </div>

    <div class="status-card">
        <h3>✓ Classification & Priority</h3>
        <p>Uses predefined rules to categorise tickets and assign priority levels.</p>
    </div>

    <div class="status-card">
        <h3>✓ Similarity Analysis</h3>
        <p>Uses TF-IDF and cosine similarity to identify related customer complaints.</p>
    </div>

    <div class="status-card">
        <h3>✓ Escalation Reports</h3>
        <p>Identifies urgent tickets and generates structured escalation summaries.</p>
    </div>

    <div class="status-card">
        <h3>✓ Ticket Management</h3>
        <p>Provides ticket search, category filters and priority filters.</p>
    </div>

    <div class="status-card">
        <h3>✓ Operational Analytics</h3>
        <p>Displays ticket metrics, category distributions and escalation insights.</p>
    </div>

</div>
""")