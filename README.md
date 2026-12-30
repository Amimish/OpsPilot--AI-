# 🤖 OpsPilot AI
### Intelligent Client Operations Platform

OpsPilot AI is a Python-powered client operations platform designed to simplify customer support ticket management through automated classification, priority detection, escalation monitoring, solution recommendations and operational analytics.

The project demonstrates how Python, data processing and Natural Language Processing techniques can be combined to build an interactive operations management application.

---

## 🚀 Key Features

- **Ticket Classification:** Automatically categorizes customer complaints.
- **Priority Detection:** Assigns ticket priorities based on complaint patterns.
- **Escalation Management:** Identifies tickets requiring urgent attention.
- **Ticket Similarity Analysis:** Uses TF-IDF and cosine similarity to identify similar complaints.
- **Solution Recommendations:** Suggests solutions based on ticket categories.
- **Ticket Management:** Search, filter and update ticket statuses.
- **Interactive Analytics:** Visualizes ticket distribution and operational metrics.
- **Escalation Reports:** Generates structured escalation summaries.

---
## 📸 Application Preview

### Main Dashboard

![OpsPilot AI Dashboard](screenshots/dashboard.png)

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Pandas | Data processing and manipulation |
| Scikit-learn | TF-IDF and cosine similarity |
| Streamlit | Interactive web application |
| Plotly | Interactive data visualizations |
| CSV | Ticket dataset storage |

---

## 🧠 How It Works

1. Customer complaints are loaded from a CSV dataset.
2. The system classifies complaints into operational categories.
3. Priority levels are assigned using predefined rules.
4. Similarity analysis compares complaints using TF-IDF.
5. The system generates solution recommendations.
6. Escalation logic identifies tickets requiring attention.
7. Results are displayed through an interactive dashboard.

**Note:** Classification, priority assignment and solution recommendations currently use rule-based logic. TF-IDF and cosine similarity provide the NLP-based similarity analysis.

---

## 📂 Project Structure

```text
opsPilot-AI/
│
├── data/
│   └── tickets.csv
│
├── src/
│   ├── main.py
│   ├── dashboard.py
│   ├── ops_engine.py
│   │
│   └── pages/
│       ├── 1_Dashboard.py
│       ├── 2_All_Tickets.py
│       ├── 3_Escalations.py
│       ├── 4_Analytics.py
│       ├── 5_Settings.py
│       └── 6_About_OpsPilot.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd opsPilot-AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run src/dashboard.py
```

The application will open in your browser.

---

## 🔮 Future Development

- Machine Learning-based ticket classification.
- LLM-powered customer support assistance.
- Advanced sentiment analysis.
- Intelligent workflow automation.
- Database integration.
- Enterprise-level deployment.

---

## 👨‍💻 Creator

**Nishit Mishra**

Python Developer | Aspiring AI/ML Engineer

Passionate about technology, data science and building intelligent applications that solve real-world problems.

---

### OpsPilot AI
*Intelligent Client Operations Platform*
