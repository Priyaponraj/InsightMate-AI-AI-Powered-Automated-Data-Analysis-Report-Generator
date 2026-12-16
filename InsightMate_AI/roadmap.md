For your **InsightMate AI – AI-Powered Automated Data Analysis & Report Generator**, I recommend using a modular Python project structure.

Instead of writing all the code in one `app.py` file, divide the project into separate modules. This makes it easier to develop, test, debug and maintain.

# **1. Technology stack**

| Component       | Technology              |
| --------------- | ----------------------- |
| Frontend        | Streamlit               |
| Backend         | Python                  |
| Data processing | Pandas, NumPy           |
| LLM             | Google Gemini API       |
| LLM integration | Gemini Function Calling |
| Visualization   | Plotly                  |
| PDF generation  | ReportLab               |
| Database        | MySQL                   |
| Environment     | PyCharm                 |
| Version control | Git, GitHub             |

# **2. Complete project folder structure**

**InsightMate_AI/**

&#x20;`app.py`&#x20;

Main application



&#x20;`requirements.txt`

&#x20;`.env` API keys and credentials

&#x20;**pages/**

- `1_Home.py`
- `2_Upload_Data.py`
- `3_Data_Cleaning.py`
- `4_Data_Analysis.py`
- `5_AI_Chatbot.py`
- `6_Report_Generator.py`
- `7_Analysis_History.py`

&#x20;**modules/**

- `data_loader.py`
- `data_cleaner.py`
- `data_profiler.py`
- `kpi_engine.py`
- `eda_engine.py`
- `visualization.py`
- `insight_generator.py`

&#x20;**llm/**

- `gemini_client.py`
- `prompt_templates.py`
- `tool_definitions.py`
- `tool_executor.py`
- `chatbot.py`

&#x20;**reports/**

- `pdf_generator.py`
- `report_content.py`
- `chart_exporter.py`

&#x20;**database/**

- `db_connection.py`
- `db_operations.py`
- `schema.sql`

&#x20;**assets/**

&#x20;**sample_data/**

&#x20;**generated_reports/**

&#x20;`README.md`

# **3. What code is needed in each file?**

Here is the responsibility of each Python file.

## **A. Main application and frontend**

| File                    | Code/functionality                                       |
| ----------------------- | -------------------------------------------------------- |
| `app.py`                | Main Streamlit application, navigation and session state |
| `1_Home.py`             | Home page and dashboard                                  |
| `2_Upload_Data.py`      | CSV and Excel upload                                     |
| `3_Data_Cleaning.py`    | Data cleaning interface                                  |
| `4_Data_Analysis.py`    | KPIs, EDA and charts                                     |
| `5_AI_Chatbot.py`       | Chat interface and conversation                          |
| `6_Report_Generator.py` | PDF download interface                                   |
| `7_Analysis_History.py` | Previous reports and datasets                            |

## **B. Data analysis modules**

These modules perform actual data analysis using Python.

| File                   | Main functions                                                    |
| ---------------------- | ----------------------------------------------------------------- |
| `data_loader.py`       | `load_csv()`, `load_excel()`                                      |
| `data_cleaner.py`      | `remove_duplicates()`, `handle_missing_values()`                  |
| `data_profiler.py`     | `get_shape()`, `get_data_types()`, `get_missing_summary()`        |
| `kpi_engine.py`        | `detect_columns()`, `calculate_kpis()`                            |
| `eda_engine.py`        | `analyze_trends()`, `correlation_analysis()`, `top_categories()`  |
| `visualization.py`     | `create_bar_chart()`, `create_line_chart()`, `create_pie_chart()` |
| `insight_generator.py` | Prepare analysis findings for AI explanations                     |

## **C. LLM and chatbot modules**

This is the intelligence layer of your application.

| File                  | Responsibility                         |
| --------------------- | -------------------------------------- |
| `gemini_client.py`    | Connect to Gemini API                  |
| `prompt_templates.py` | Store system prompts and instructions  |
| `tool_definitions.py` | Define Python tools the LLM can call   |
| `tool_executor.py`    | Execute approved Python functions      |
| `chatbot.py`          | Manage user questions and AI responses |

### **How these files communicate**

**chatbot.py**

User asks a question

**gemini_client.py**

Send question to LLM

**tool_definitions.py**

LLM selects an available tool

**tool_executor.py**

Validate and execute the selected tool

**kpi_engine.py / eda_engine.py**

Perform actual calculations

**Gemini generates explanation**

Return answer to chatbot

**Important:** Never let the LLM execute arbitrary Python code or unrestricted SQL. Give it a fixed set of approved analysis tools, validate arguments and limit access to the uploaded dataset.

## **D. PDF report modules**

| File                | Responsibility                         |
| ------------------- | -------------------------------------- |
| `pdf_generator.py`  | Create and format PDF                  |
| `report_content.py` | Prepare executive summary and findings |
| `chart_exporter.py` | Export charts as images for PDF        |

## **E. Database modules**

| File               | Responsibility                       |
| ------------------ | ------------------------------------ |
| `db_connection.py` | Connect Python to MySQL              |
| `db_operations.py` | Insert and retrieve analysis history |
| `schema.sql`       | Create database tables               |

Suggested MySQL tables:

- `users`
- `datasets`
- `analysis_history`
- `chat_history`
- `generated_reports`

# **4. requirements.txt**

These are the initial packages you need.

```

streamlit
pandas
numpy
openpyxl
plotly
matplotlib
seaborn
google-genai
python-dotenv
reportlab
Pillow
mysql-connector-python

```

Install them using:

```
pip install -r requirements.txt
```

# **5. How the complete application works**

| Stage         | Input                        | Output               |
| ------------- | ---------------------------- | -------------------- |
| Upload        | Excel/CSV                    | DataFrame            |
| Cleaning      | Raw DataFrame                | Clean DataFrame      |
| Profiling     | Clean DataFrame              | Data quality summary |
| KPI Engine    | Dataset columns              | KPI values           |
| EDA           | Dataset                      | Trends and charts    |
| LLM           | Questions + analysis results | Explanations         |
| Chatbot       | User questions               | Answers              |
| PDF Generator | KPIs + charts + insights     | PDF report           |
| MySQL         | Analysis information         | Saved history        |

# **6. Initial setup in PyCharm**

Create the project:

```
mkdir InsightMate_AI
cd InsightMate_AI

python -m venv venv
```

Activate the virtual environment on Windows:

```
venv\Scripts\activate
```

Install packages:

```
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=insightmate_db
```

Never upload `.env` to GitHub. Add it to `.gitignore`.

# **7. Development order**

I recommend developing in this sequence:

## **Project development checklist**

**Your progress**

# **0%**

Create project folder and virtual environment

Setup

Build Streamlit home page and navigation

Frontend

Implement CSV and Excel upload

Data ingestion

Implement data cleaning and profiling

Data processing

Build automatic KPI detection

Analytics

Build EDA and interactive charts

Analytics

Connect Gemini API

LLM

Implement LLM function calling

LLM

Build dataset-aware chatbot

LLM

Implement PDF report generator

Automation

Connect MySQL and save history

Database

Test and deploy application

Deployment

# **8. My suggestion: Build the first working version before adding everything**

Don't start with MySQL, chatbot and PDF simultaneously.

First build these five files:

```
InsightMate_AI/
│
├── app.py
├── requirements.txt
│
└── modules/
    ├── data_loader.py
    ├── data_cleaner.py
    ├── kpi_engine.py
    └── visualization.py
```

Once this works, add the LLM folder and chatbot.

**Your first milestone:** Upload a CSV file, clean the data, automatically calculate KPIs and display charts.

Then we will integrate Gemini so users can ask questions about the dataset.

This approach will help you understand every module instead of just copying a large amount of code.