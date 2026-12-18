# InsightMate AI – AI-Powered Automated Data Analysis & Report Generator

**InsightMate AI** is an intelligent data analytics application built using Python and Streamlit that automates the process of data analysis, data cleaning, KPI generation, visualization, and report creation.

The application allows users to upload datasets, automatically clean data, generate meaningful insights, explore visualizations, and interact with an AI-powered chatbot to understand their data more effectively.

## 🌐 Live Application

🔗 **Live Demo:** [InsightMate AI – Launch Application](https://insightmate-ai-ai-powered-automated-data-analysis-report-gener.streamlit.app/)

Try the live application to explore automated data analysis, data cleaning, KPI generation, interactive visualizations, Gemini AI-powered insights, and PDF report generation.


## 🚀 Project Overview

Analyzing large datasets manually can be time-consuming and requires technical knowledge.

InsightMate AI simplifies this process by providing an interactive platform where users can upload their datasets and perform automated exploratory data analysis (EDA), generate KPIs, visualize trends, and obtain AI-generated analytical insights.

## ✨ Key Features

- **Multiple File Format Support:** Upload CSV, XLS, and XLSX datasets.
- **Automated Data Loading:** Load and process uploaded datasets using Pandas.
- **Data Cleaning:** Identify and handle missing values and duplicate records.
- **Data Preprocessing:** Prepare datasets for further analysis.
- **Automated KPI Generation:** Identify important metrics and generate meaningful KPIs.
- **Exploratory Data Analysis (EDA):** Understand dataset structure, distributions, and patterns.
- **Data Visualization:** Generate interactive and informative charts using Matplotlib.
- **AI-Generated Insights:** Use Google Gemini AI to generate analytical findings.
- **AI Chatbot:** Ask questions about uploaded datasets and receive AI-powered responses.
- **PDF Report Generation:** Generate downloadable analytical reports with charts and findings.
- **Interactive Dashboard:** Explore data analysis results through a user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Category             | Technologies         |
| -------------------- | -------------------- |
| Programming Language | Python               |
| Frontend / UI        | Streamlit            |
| Data Analysis        | Pandas, NumPy        |
| Data Visualization   | Matplotlib           |
| AI Integration       | Google Gemini API    |
| Report Generation    | PDF Generator        |
| File Processing      | CSV, Excel           |
| Development Tools    | VS Code, Git, GitHub |

## 📂 Project Structure

```text
InsightMate_AI/
│
├── app.py
│
├── modules/
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── kpi_engine.py
│   ├── visualization.py
│   ├── insight_generator.py
│   ├── gemini_client.py
│   └── chatbot.py
│
├── reports/
│   ├── pdf_generator.py
│   ├── report_content.py
│   └── chart_exporter.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Update the folder structure if your actual project contains additional files or different folder names.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Priyaponraj/InsightMate_AI.git
```

### 2. Navigate to the Project Folder

```bash
cd InsightMate_AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Important:** Never upload your actual API key or `.env` file to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Application Workflow

1. Upload a CSV or Excel dataset.
2. Load and inspect the uploaded data.
3. Identify missing values and duplicate records.
4. Clean and preprocess the dataset.
5. Generate important KPIs automatically.
6. Explore visualizations and analytical patterns.
7. Generate AI-powered insights using Gemini.
8. Interact with the AI chatbot to ask questions about the dataset.
9. Generate and download a PDF analytical report.

## 🧠 Key Learning Outcomes

Through this project, I gained practical experience in:

- Building data analytics applications using Python.
- Performing automated data cleaning and preprocessing.
- Working with Pandas and NumPy for data manipulation.
- Implementing exploratory data analysis.
- Developing KPI generation logic.
- Creating meaningful data visualizations.
- Integrating Google Gemini AI into Python applications.
- Building interactive applications using Streamlit.
- Generating automated PDF reports.
- Organizing Python applications using modular programming.

## 🔮 Future Enhancements

- Multi-file dataset analysis.
- Automated relational database and Star Schema generation.
- MySQL database integration.
- Secure, read-only SQL query execution.
- Advanced statistical analysis and predictive analytics.
- More interactive dashboard visualizations.

## 👩‍💻 Developer

**Priya Darshini P**

**Technical Skills:** Python | SQL | MySQL | Pandas | NumPy | Streamlit  | Data Analytics

- GitHub: [Priyaponraj](https://github.com/Priyaponraj)
- LinkedIn: [Priya Darshini](https://www.linkedin.com/in/priyadarshiniponraj15/)

## ⭐ Acknowledgement

This project was developed as a practical learning initiative to explore Python-based data analytics, automation, data visualization, and Generative AI integration.

---

**If you find this project useful, consider giving it a ⭐ on GitHub!**
