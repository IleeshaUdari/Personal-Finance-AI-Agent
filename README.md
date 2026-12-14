# 💰 Personal Finance AI Agent — Autonomous Financial Planning & Expense Intelligence

## AI-Powered Personal Finance Tracking, Budgeting & Advisory System

An autonomous personal finance AI agent built with FastAPI and Streamlit that tracks income, expenses, budgets, and savings goals through a persistent financial data store while delivering personalized financial insights and spending recommendations.

The system combines:

- Modular REST API backend developed using Python and FastAPI (`main.py`, `api.py`)
- Autonomous financial reasoning & advisory agent (`persoanl_finance_agent.py`) with persistent storage (`finance_store.py`, `data/`)
- Interactive personal finance dashboard & AI advisor built with Streamlit (`app.py`)

---

# 📌 Project Overview

Managing personal budgets, tracking daily expenses, and making data-backed savings decisions often becomes difficult due to:

- Scattered expense records across multiple categories and accounts
- Lack of proactive alerts when spending approaches budget limits
- Manual effort required to summarize monthly cash flow and savings trends
- Generic financial advice that ignores a user's actual transaction history

This system combines a structured personal finance data store with an AI agent that reasons directly over real income, expense, and budget records.

The financial intelligence is generated using:

- Persistent financial transaction & budget store (`finance_store.py` & `data/`)
- Tool-enabled Personal Finance AI Agent (`persoanl_finance_agent.py`)
- Clean FastAPI endpoints (`api.py` & `main.py`)
- End-to-end automated verification (`test_end_to_end.py`) and Streamlit UI (`app.py`)

---

# 🎯 Project Objectives

The objectives of this system are:

- Track personal income, categorized expenses, and savings goals in one place
- Provide an AI financial advisor grounded in the user's real transaction data
- Automate monthly cash-flow summaries, budget checks, and spending insights
- Ensure data persistence and API reliability with end-to-end testing (`test_end_to_end.py`)
- Deliver a clean, intuitive Streamlit interface for daily money management

---

# 🧠 AI & Backend Architecture

## Core Agent & Storage Engine

### FastAPI + Personal Finance Agent + Persistent Store

The system uses a clean modular architecture because:

- Separates HTTP API routing (`api.py`, `main.py`) from AI agent reasoning (`persoanl_finance_agent.py`)
- Isolates transaction and budget persistence inside `finance_store.py` and `data/`
- Grounds every AI financial recommendation in actual stored balances and transactions
- Validates full workflow reliability using automated end-to-end tests (`test_end_to_end.py`)

---

# 🔍 Financial Tracking & AI Advisory Pipeline

The platform processes personal financial data and user queries across structured stages.

## Transaction & Budget Management

Includes:

- Income and expense logging with categories and dates
- Monthly budget allocation and threshold tracking
- Net cash-flow, savings rate, and category breakdown calculations
- Persistent local data storage (`finance_store.py` & `data/`)

---

## Autonomous AI Financial Advisor

Stored financial records are queried by the AI agent to deliver tailored guidance:

- Natural-language Q&A over personal spending ("How much did I spend on food this month?")
- Anomaly and overspending detection across budget categories
- Actionable savings recommendations and goal planning

---

## Data Integrity & End-to-End Reliability

The system maintains financial accuracy by:

- Centralizing all read/write operations through `finance_store.py`
- Grounding agent responses strictly in retrieved user financial records
- Verifying agent workflows, storage updates, and API endpoints via `test_end_to_end.py`

---

# 🏗 System Architecture

```text
User
 ↓
Streamlit Personal Finance Dashboard (app.py)
 ↓
FastAPI Entry & API Endpoints (main.py → api.py)
 ↓
Personal Finance AI Agent (persoanl_finance_agent.py)
 ↓
Persistent Finance Store (finance_store.py & data/)
 ↓
Grounded Financial Insights, Budget Alerts & Cash-Flow Summary
```

---

# 🖥 User Interface (Streamlit)

The frontend dashboard was developed using:

## Streamlit

The UI allows users to manage daily transactions and consult the AI financial advisor effortlessly without touching backend scripts.

Users can:

- Log new income and expense transactions
- Monitor budget progress, category breakdowns, and net savings
- Chat directly with the Personal Finance AI Agent for personalized insights
- Review historical financial summaries in a clean interface

---

# ✨ UI Features

## Transaction & Budget Control Panel

The user can manage:

- Transaction entry (Amount, Category, Type, Description, Date)
- Category budget limits & savings targets
- Interactive AI Financial Advisor chat prompt

---

## Financial Analysis Process

The application:

1. Receives transaction updates or user questions in Streamlit (`app.py`)
2. Sends requests to the FastAPI backend (`main.py` $\rightarrow$ `api.py`)
3. Reads or updates financial records via `finance_store.py`
4. Invokes the AI agent (`persoanl_finance_agent.py`) to analyze cash flow and budgets
5. Displays updated financial metrics and grounded AI advice in the UI

---

## Output

The application displays:

- Total income, total expenses, and net savings balance
- Category-wise spending breakdown & budget status
- Personalized AI financial recommendations & answers

---

# 🛠 Technology Stack

## Programming

- Python

## Backend & API

- FastAPI (`main.py`, `api.py`)
- Uvicorn

## AI Agent & Data Persistence

- Personal Finance AI Agent (`persoanl_finance_agent.py`)
- Persistent Finance Data Store (`finance_store.py`, `data/`)

## Frontend & Testing

- Streamlit (`app.py`)
- End-to-End Test Suite (`test_end_to_end.py`)

## Development Tools

- Visual Studio Code
- Git

---

# 📂 Project Structure

```text
Personal-Finance-AI-Agent/
│
├── .streamlit/
│     Streamlit configuration & theme settings
│
├── data/
│     Persistent transaction, budget & financial records storage
│
├── app.py
│     Streamlit personal finance dashboard & AI advisor UI
│
├── main.py
│     FastAPI application entry point
│
├── api.py
│     FastAPI REST API route definitions
│
├── persoanl_finance_agent.py
│     Core AI agent reasoning & financial advisory engine
│
├── finance_store.py
│     Data persistence layer for transactions, budgets & balances
│
├── test_end_to_end.py
│     Automated end-to-end integration test suite
│
├── requirements.txt
│     Project dependencies
│
└── README.md
```

---

# ⚙ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Configure environment variables

Set your LLM API key in a `.env` file or system environment:

```env
OPENAI_API_KEY=your_api_key_here
```

---

# ▶ Run Application

## Step 1: Start the FastAPI backend

```bash
uvicorn main:app --reload
```

## Step 2: Start the Streamlit frontend

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🧪 Run End-to-End Tests

Verify the agent, data store, and API pipeline:

```bash
python test_end_to_end.py
```

---

# 🔄 System Workflow

```text
User Transaction / Finance Query
        ↓
Streamlit Frontend (app.py)
        ↓
FastAPI Endpoints (api.py)
        ↓
Finance Store (finance_store.py) ↔ AI Agent (persoanl_finance_agent.py)
        ↓
Grounded Cash-Flow & Budget Analysis
        ↓
Streamlit Dashboard & Advisor Output
```

---

# 📊 System Evaluation

The platform performance is evaluated using:

## End-to-End Functional Reliability

Verified through automated integration testing (`test_end_to_end.py`) across storage and agent flows.

---

## Financial Data Grounding

Ensures AI advisor calculations and answers match exact balances in `finance_store.py`.

---

## Response Latency

Measures FastAPI + AI agent turnaround time for real-time financial Q&A.

---

# 🌐 Repository Visibility

This is a **Public Repository**.

The source code, FastAPI backend, AI agent logic, persistent store, end-to-end tests, and Streamlit UI are open for portfolio review and demonstration.

---

# 🚀 Future Improvements

Future upgrades:

- Automated bank statement CSV / PDF import and categorization
- Recurring bill reminders & subscription tracking
- Interactive multi-month cash-flow forecasting charts
- PostgreSQL / SQLite database migration for multi-user support
- Cloud deployment with Docker
- User authentication & encrypted financial vaults

---

# 👨‍💻 Developed By

 FastAPI + Personal Finance AI Agent + Streamlit Application Built ❤️ by <a href="https://github.com/IleeshaUdari"><strong>M.G.Ileesha Udari Sasmitha</strong></a>
````[cite: 10]
