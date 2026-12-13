from __future__ import annotations

import csv
import html
import io
import json
import uuid
from typing import Any, Dict, List, Sequence

import plotly.graph_objects as go
import streamlit as st

from finance_store import (
    STANDARD_CATEGORIES,
    add_user_recurring,
    add_user_transaction,
    compute_affordability,
    compute_budget_plan,
    compute_category_expenses,
    compute_savings_metrics,
    compute_spending_analysis,
    create_user,
    delete_user_recurring,
    delete_user_transaction,
    get_user_recurring,
    get_user_transactions,
    list_users,
    reset_to_defaults,
    update_user_profile,
)
from persoanl_finance_agent import AVAILABLE_MODELS, ask_detailed

st.set_page_config(
    page_title="FinPulse AI · Personal Finance Agent",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom Fintech Styling
# ---------------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background: radial-gradient(circle at 10% 10%, #0b192c 0%, #060d18 55%, #040810 100%);
    color: #e2e8f0;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a1424 0%, #070e1a 100%);
    border-right: 1px solid rgba(52, 211, 153, 0.16);
}

.hero-banner {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.16) 0%, rgba(14, 165, 233, 0.12) 50%, rgba(99, 102, 241, 0.14) 100%);
    border: 1px solid rgba(52, 211, 153, 0.28);
    border-radius: 18px;
    padding: 1.25rem 1.6rem;
    margin-bottom: 1.1rem;
    backdrop-filter: blur(12px);
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
}

.hero-title {
    font-size: 1.65rem;
    font-weight: 800;
    background: linear-gradient(90deg, #6ee7b7 0%, #38bdf8 55%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    letter-spacing: -0.02em;
}

.hero-sub {
    color: #94a3b8;
    font-size: 0.92rem;
    margin-top: 0.25rem;
}

.hero-badges {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
}

.pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.32rem 0.75rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(148, 163, 184, 0.25);
    color: #cbd5e1;
}

.pill-emerald {
    border-color: rgba(52, 211, 153, 0.45);
    color: #6ee7b7;
    background: rgba(16, 185, 129, 0.12);
}

.pill-sky {
    border-color: rgba(56, 189, 248, 0.45);
    color: #7dd3fc;
    background: rgba(14, 165, 233, 0.12);
}

.pill-amber {
    border-color: rgba(251, 191, 36, 0.45);
    color: #fde68a;
    background: rgba(245, 158, 11, 0.12);
}

.pill-rose {
    border-color: rgba(244, 63, 94, 0.45);
    color: #fda4af;
    background: rgba(244, 63, 94, 0.12);
}

.kpi-card {
    background: linear-gradient(160deg, rgba(15, 23, 42, 0.92) 0%, rgba(15, 23, 42, 0.68) 100%);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 16px;
    padding: 1rem 1.2rem;
    transition: transform 0.2s ease, border-color 0.2s ease;
    height: 100%;
}

.kpi-card:hover {
    transform: translateY(-2px);
    border-color: rgba(52, 211, 153, 0.45);
}

.kpi-label {
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94a3b8;
    margin-bottom: 0.35rem;
}

.kpi-value {
    font-size: 1.55rem;
    font-weight: 800;
    color: #f8fafc;
    line-height: 1.15;
}

.kpi-delta {
    margin-top: 0.45rem;
    font-size: 0.8rem;
    font-weight: 600;
}

.delta-good { color: #34d399; }
.delta-warn { color: #fbbf24; }
.delta-bad { color: #fb7185; }
.delta-muted { color: #94a3b8; }

.ai-card {
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(56, 189, 248, 0.26);
    border-radius: 16px;
    padding: 1.15rem 1.3rem;
    margin-top: 0.65rem;
    margin-bottom: 0.65rem;
}

.ai-mini-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.7rem;
    margin: 0.85rem 0;
}

.ai-mini-box {
    background: rgba(2, 6, 23, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.16);
    border-radius: 12px;
    padding: 0.65rem 0.8rem;
}

.ai-mini-label {
    font-size: 0.72rem;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.ai-mini-val {
    font-size: 1.05rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-top: 0.15rem;
}

.insight-box {
    background: rgba(16, 185, 129, 0.08);
    border-left: 3px solid #10b981;
    border-radius: 0 10px 10px 0;
    padding: 0.65rem 0.9rem;
    margin-bottom: 0.55rem;
    font-size: 0.9rem;
    color: #e2e8f0;
}

.arch-card {
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 14px;
    padding: 1rem 1.15rem;
    height: 100%;
}

.fp-table-wrap {
    width: 100%;
    overflow-x: auto;
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.18);
    background: rgba(15, 23, 42, 0.72);
    margin: 0.5rem 0 0.85rem 0;
}

.fp-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88rem;
    color: #e2e8f0;
}

.fp-table th {
    text-align: left;
    padding: 0.72rem 0.95rem;
    background: rgba(2, 6, 23, 0.65);
    color: #94a3b8;
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    border-bottom: 1px solid rgba(148, 163, 184, 0.18);
}

.fp-table td {
    padding: 0.68rem 0.95rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.1);
}

.fp-table tr:last-child td {
    border-bottom: none;
}

.fp-table tr:hover td {
    background: rgba(56, 189, 248, 0.06);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    background: rgba(15, 23, 42, 0.55);
    padding: 0.4rem;
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.14);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    padding: 0.5rem 1rem;
    font-weight: 600;
    color: #94a3b8;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.25), rgba(14, 165, 233, 0.22)) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(52, 211, 153, 0.35);
}

@media (max-width: 900px) {
    .ai-mini-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
</style>
""",
    unsafe_allow_html=True,
)


def fmt_lkr(amount: float) -> str:
    return f"LKR {amount:,.0f}"


def render_html_table(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> None:
    th_html = "".join(f"<th>{html.escape(str(h))}</th>" for h in headers)
    tr_list = []
    for row in rows:
        cells = []
        for val in row:
            text = str(val)
            if text in {"Under Cap", "Already in Transactions"}:
                cell = f'<span class="pill-badge pill-emerald" style="padding:0.15rem 0.55rem;font-size:0.74rem;">{html.escape(text)}</span>'
            elif text in {"Over Cap"}:
                cell = f'<span class="pill-badge pill-rose" style="padding:0.15rem 0.55rem;font-size:0.74rem;">{html.escape(text)}</span>'
            elif text in {"Additional Fixed Bill"}:
                cell = f'<span class="pill-badge pill-amber" style="padding:0.15rem 0.55rem;font-size:0.74rem;">{html.escape(text)}</span>'
            else:
                cell = html.escape(text)
            cells.append(f"<td>{cell}</td>")
        tr_list.append(f"<tr>{''.join(cells)}</tr>")
    st.markdown(
        f'<div class="fp-table-wrap"><table class="fp-table"><thead><tr>{th_html}</tr></thead><tbody>{"".join(tr_list)}</tbody></table></div>',
        unsafe_allow_html=True,
    )


def rows_to_csv(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(headers)
    writer.writerows(rows)
    return buf.getvalue()


def init_session_state() -> None:
    if "selected_user_id" not in st.session_state:
        st.session_state.selected_user_id = "1"
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = {}
    if "thread_ids" not in st.session_state:
        st.session_state.thread_ids = {}
    if "pending_prompt" not in st.session_state:
        st.session_state.pending_prompt = None
    if "selected_model" not in st.session_state:
        st.session_state.selected_model = AVAILABLE_MODELS[0]


def get_thread_id(user_id: str) -> str:
    if user_id not in st.session_state.thread_ids:
        st.session_state.thread_ids[user_id] = f"finpulse-{user_id}-{uuid.uuid4().hex[:8]}"
    return st.session_state.thread_ids[user_id]


def render_structured_card(
    analysis: Dict[str, Any],
    tool_trace: List[Dict[str, Any]],
    latency: float,
    model_used: str,
) -> None:
    verdict = analysis.get("affordability_verdict")
    verdict_html = ""
    if verdict:
        v_lower = verdict.lower()
        pill_cls = (
            "pill-emerald"
            if "comfortable" in v_lower
            else "pill-amber"
            if "stretch" in v_lower
            else "pill-rose"
        )
        verdict_html = f'<span class="pill-badge {pill_cls}">Affordability: {html.escape(str(verdict))}</span>'

    score = analysis.get("financial_health_score")
    score_html = (
        f'<span class="pill-badge pill-sky">Health Score: {score}/100</span>'
        if score is not None
        else ""
    )

    st.markdown(
        f"""
<div class="ai-card">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem; margin-bottom:0.55rem;">
        <div style="display:flex; gap:0.45rem; flex-wrap:wrap; align-items:center;">
            <span class="pill-badge pill-emerald">{html.escape(str(analysis.get("request_type", "Financial Analysis")))}</span>
            {verdict_html}
            {score_html}
        </div>
        <span class="pill-badge">⚡ {html.escape(str(model_used))} · {latency:.2f}s · {len(tool_trace)} tools</span>
    </div>
    <div style="color:#e2e8f0; font-size:0.95rem; line-height:1.55;">
        {html.escape(str(analysis.get("summary", "")))}
    </div>
    <div class="ai-mini-grid">
        <div class="ai-mini-box">
            <div class="ai-mini-label">Monthly Income</div>
            <div class="ai-mini-val">{fmt_lkr(analysis.get("monthly_income", 0))}</div>
        </div>
        <div class="ai-mini-box">
            <div class="ai-mini-label">Total Expenses</div>
            <div class="ai-mini-val">{fmt_lkr(analysis.get("total_expenses", 0))}</div>
        </div>
        <div class="ai-mini-box">
            <div class="ai-mini-label">Available Savings</div>
            <div class="ai-mini-val">{fmt_lkr(analysis.get("available_savings", 0))} ({analysis.get("savings_percentage", 0)}%)</div>
        </div>
        <div class="ai-mini-box">
            <div class="ai-mini-label">Top Category</div>
            <div class="ai-mini-val">{html.escape(str(analysis.get("highest_expense_category", "N/A")))}</div>
        </div>
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    highlights = analysis.get("budget_highlights") or []
    recs = analysis.get("recommendations") or []

    if highlights or recs:
        c1, c2 = st.columns([1, 1]) if (highlights and recs) else (st.container(), None)
        if recs:
            with c1:
                st.markdown("**Actionable Recommendations**")
                for idx, rec in enumerate(recs, start=1):
                    st.markdown(f"{idx}. {rec}")
        if highlights:
            target = c2 if c2 is not None else c1
            with target:
                st.markdown("**Key Breakdown & Budget Highlights**")
                for item in highlights:
                    st.markdown(f"- {item}")

    if tool_trace:
        tool_names = " → ".join(t["tool_name"] for t in tool_trace)
        with st.expander(f"ðŸ” LangGraph Tool Execution Trace ({len(tool_trace)} calls: {tool_names})"):
            for i, step in enumerate(tool_trace, start=1):
                st.markdown(f"**Step {i}: `{step['tool_name']}`**")
                t_col1, t_col2 = st.columns([1, 2])
                with t_col1:
                    st.caption("Arguments")
                    st.json(step.get("args", {}))
                with t_col2:
                    st.caption("Tool Output")
                    out = step.get("output")
                    if isinstance(out, (dict, list)):
                        st.json(out)
                    else:
                        st.code(str(out))


def execute_agent_query(user_id: str, prompt: str) -> None:
    history = st.session_state.chat_history.setdefault(user_id, [])
    history.append({"role": "user", "content": prompt})

    thread_id = get_thread_id(user_id)
    model_name = st.session_state.selected_model

    with st.spinner(f"FinPulse AI ({model_name}) is analyzing live financial tools..."):
        try:
            res = ask_detailed(
                question=prompt,
                user_id=user_id,
                thread_id=thread_id,
                model_name=model_name,
            )
            history.append(
                {
                    "role": "assistant",
                    "analysis": res["analysis"].model_dump(),
                    "tool_trace": res["tool_trace"],
                    "latency": res["latency_seconds"],
                    "model_used": res["model_used"],
                }
            )
        except Exception as exc:
            history.append(
                {
                    "role": "error",
                    "content": f"Agent execution failed: {exc}",
                }
            )


init_session_state()

# ---------------------------------------------------------------------------
# Sidebar Control Center
# ---------------------------------------------------------------------------
users = list_users()
if st.session_state.selected_user_id not in users:
    st.session_state.selected_user_id = next(iter(users))

with st.sidebar:
    st.markdown("### 💎 FinPulse AI")
    st.caption("LangChain + LangGraph Personal Finance Copilot")

    user_ids = list(users.keys())
    selected_uid = st.selectbox(
        "Active User Profile",
        options=user_ids,
        index=user_ids.index(st.session_state.selected_user_id),
        format_func=lambda uid: f"#{uid} · {users[uid]['name']} ({fmt_lkr(users[uid]['monthly_income'])})",
    )
    st.session_state.selected_user_id = selected_uid
    active_user = users[selected_uid]

    st.session_state.selected_model = st.selectbox(
        "LLM Engine",
        options=AVAILABLE_MODELS,
        index=AVAILABLE_MODELS.index(st.session_state.selected_model)
        if st.session_state.selected_model in AVAILABLE_MODELS
        else 0,
        help="Model used by the LangChain tool-calling agent.",
    )

    with st.expander(" Edit Active User Goals", expanded=False):
        with st.form("edit_profile_form"):
            new_income = st.number_input(
                "Monthly Income (LKR)",
                min_value=1000.0,
                value=float(active_user["monthly_income"]),
                step=5000.0,
            )
            new_goal = st.number_input(
                "Monthly Savings Goal (LKR)",
                min_value=0.0,
                value=float(active_user["savings_goal"]),
                step=1000.0,
            )
            if st.form_submit_button("Update Profile", width='stretch'):
                update_user_profile(
                    selected_uid,
                    monthly_income=new_income,
                    savings_goal=new_goal,
                )
                st.success("Profile updated!")
                st.rerun()

    with st.expander("➕ Create New User Profile", expanded=False):
        with st.form("create_user_form"):
            c_name = st.text_input("Full Name", placeholder="e.g., Dilshan")
            c_inc = st.number_input("Monthly Income (LKR)", min_value=5000.0, value=140000.0, step=5000.0)
            c_goal = st.number_input("Savings Goal (LKR)", min_value=0.0, value=30000.0, step=2500.0)
            if st.form_submit_button("Create & Switch", width='stretch'):
                if c_name.strip():
                    new_uid = create_user(c_name, c_inc, c_goal)
                    st.session_state.selected_user_id = new_uid
                    st.success(f"Created profile for {c_name}!")
                    st.rerun()
                else:
                    st.warning("Please enter a user name.")

    st.divider()
    col_sb1, col_sb2 = st.columns(2)
    with col_sb1:
        if st.button("🧹 New Chat", width='stretch'):
            st.session_state.chat_history[selected_uid] = []
            st.session_state.thread_ids[selected_uid] = (
                f"finpulse-{selected_uid}-{uuid.uuid4().hex[:8]}"
            )
            st.rerun()
    with col_sb2:
        if st.button("Reset Data", width='stretch'):
            reset_to_defaults()
            st.session_state.chat_history = {}
            st.toast("Seed demo data restored!", icon="✅")
            st.rerun()

    st.caption("Currency: **LKR (Sri Lankan Rupees)**")
    st.caption("Persistence: `data/finance_data.json`")

# ---------------------------------------------------------------------------
# Compute Live Metrics for Active User
# ---------------------------------------------------------------------------
savings = compute_savings_metrics(selected_uid)
analysis_data = compute_spending_analysis(selected_uid)
cat_data = compute_category_expenses(selected_uid)
transactions = get_user_transactions(selected_uid)
recurring = get_user_recurring(selected_uid)

# ---------------------------------------------------------------------------
# Hero Header & Top KPI Cards
# ---------------------------------------------------------------------------
goal_status_pill = (
    '<span class="pill-badge pill-emerald"> Savings Goal On Track</span>'
    if savings["meets_savings_goal"]
    else '<span class="pill-badge pill-rose">â— Below Savings Goal</span>'
)

st.markdown(
    f"""
<div class="hero-banner">
    <div>
        <h1 class="hero-title">FinPulse AI · Personal Finance Intelligence</h1>
        <div class="hero-sub">
            Active Portfolio: <strong style="color:#f8fafc;">{html.escape(active_user['name'])}</strong> (User #{selected_uid}) · Real-time LangChain Agent + Interactive Financial Telemetry
        </div>
    </div>
    <div class="hero-badges">
        {goal_status_pill}
        <span class="pill-badge pill-sky">🤖 {html.escape(st.session_state.selected_model)}</span>
        <span class="pill-badge"> Active Tools</span>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f"""
<div class="kpi-card">
    <div class="kpi-label">Monthly Income</div>
    <div class="kpi-value">{fmt_lkr(savings['monthly_income'])}</div>
    <div class="kpi-delta delta-muted">Target Savings: {fmt_lkr(savings['savings_goal'])}</div>
</div>
""",
        unsafe_allow_html=True,
    )

with k2:
    extra_rec = savings["additional_recurring_not_in_transactions"]
    st.markdown(
        f"""
<div class="kpi-card">
    <div class="kpi-label">Committed Expenses</div>
    <div class="kpi-value">{fmt_lkr(savings['committed_total_expenses'])}</div>
    <div class="kpi-delta delta-muted">Tx: {fmt_lkr(savings['logged_transaction_expenses'])} + Fixed: {fmt_lkr(extra_rec)}</div>
</div>
""",
        unsafe_allow_html=True,
    )

with k3:
    net_sav = savings["net_savings_after_all_commitments"]
    buffer = savings["free_buffer_after_goal"]
    delta_cls = "delta-good" if savings["meets_savings_goal"] else "delta-bad"
    delta_txt = (
        f"+{fmt_lkr(buffer)} buffer above goal"
        if savings["meets_savings_goal"]
        else f"-{fmt_lkr(savings['goal_gap'])} short of goal"
    )
    st.markdown(
        f"""
<div class="kpi-card">
    <div class="kpi-label">Net Disposable Savings</div>
    <div class="kpi-value">{fmt_lkr(net_sav)}</div>
    <div class="kpi-delta {delta_cls}">{savings['savings_percentage']}% rate · {delta_txt}</div>
</div>
""",
        unsafe_allow_html=True,
    )

with k4:
    score = analysis_data["financial_health_score"]
    h_cls = (
        "delta-good" if score >= 65 else "delta-warn" if score >= 45 else "delta-bad"
    )
    st.markdown(
        f"""
<div class="kpi-card">
    <div class="kpi-label">Financial Health Score</div>
    <div class="kpi-value">{score} <span style="font-size:1rem;color:#94a3b8;">/ 100</span></div>
    <div class="kpi-delta {h_cls}">{analysis_data['health_label']} · Top: {html.escape(analysis_data['highest_expense_category'])}</div>
</div>
""",
        unsafe_allow_html=True,
    )

st.write("")

# ---------------------------------------------------------------------------
# Main 5-Tab Workspace
# ---------------------------------------------------------------------------
tab_chat, tab_analytics, tab_lab, tab_ledger, tab_arch = st.tabs(
    [
        "🤖 AI Financial Advisor",
        "📈 Analytics & Intelligence",
        "🧮 Affordability & Budget Lab",
        "💳 Transactions & Recurring",
        "ðŸ—️ Architecture & API",
    ]
)

# ---------------------------------------------------------------------------
# TAB 1: AI FINANCIAL ADVISOR
# ---------------------------------------------------------------------------
with tab_chat:
    st.markdown("#### Quick Interview Demo Prompts")
    demo_prompts = [
        ("📊 Full Spending Audit", "Give me a complete spending analysis, recurring bills review, and financial health score."),
        ("📱 Affordability Check", "Can I afford a LKR 25,000 smartphone right now or in 3 monthly installments?"),
        ("🎯 Build LKR Budget", "Create a realistic monthly budget for me that protects my savings goal."),
        (" Food Deep-Dive", "How much am I spending on Food and how can I optimize it?"),
        (" Recurring Bills", "List all my recurring expenses and tell me what percentage of my income they take."),
        ("➕ Log Expense (AI)", "Add a new expense of LKR 2,500 for Lunch under Food and show my updated savings."),
    ]
    p_cols = st.columns(3)
    for idx, (label, prompt_text) in enumerate(demo_prompts):
        with p_cols[idx % 3]:
            if st.button(label, key=f"demo_btn_{idx}", width='stretch'):
                st.session_state.pending_prompt = prompt_text

    st.divider()

    queued = st.session_state.pending_prompt
    if queued:
        st.session_state.pending_prompt = None
        execute_agent_query(selected_uid, queued)
        st.rerun()

    user_history = st.session_state.chat_history.get(selected_uid, [])
    if not user_history:
        st.info(
            f"Ask FinPulse AI anything about **{active_user['name']}'s** finances — "
            "or click one of the quick scenario buttons above to watch the LangGraph agent invoke live tools."
        )

    for msg in user_history:
        if msg["role"] == "user":
            with st.chat_message("user", avatar="👤"):
                st.markdown(msg["content"])
        elif msg["role"] == "assistant":
            with st.chat_message("assistant", avatar="💎"):
                render_structured_card(
                    msg["analysis"],
                    msg["tool_trace"],
                    msg["latency"],
                    msg["model_used"],
                )
        elif msg["role"] == "error":
            with st.chat_message("assistant", avatar="âš ï¸"):
                st.error(msg["content"])

    chat_prompt = st.chat_input(
        f"Ask FinPulse AI about {active_user['name']}'s budget, affordability, savings, or log an expense..."
    )
    if chat_prompt:
        execute_agent_query(selected_uid, chat_prompt)
        st.rerun()

# ---------------------------------------------------------------------------
# TAB 2: ANALYTICS & SPENDING INTELLIGENCE
# ---------------------------------------------------------------------------
with tab_analytics:
    ch1, ch2 = st.columns([1.05, 1])

    with ch1:
        st.markdown("#### Category Expense Distribution")
        if cat_data["categories"]:
            cats = [c["category"] for c in cat_data["categories"]]
            amts = [c["amount"] for c in cat_data["categories"]]
            fig_donut = go.Figure(
                go.Pie(
                    labels=cats,
                    values=amts,
                    hole=0.58,
                    marker=dict(
                        colors=[
                            "#10b981",
                            "#38bdf8",
                            "#a78bfa",
                            "#f59e0b",
                            "#f43f5e",
                            "#14b8a6",
                        ]
                    ),
                    textposition="inside",
                    textinfo="percent+label",
                    hovertemplate="<b>%{label}</b><br>LKR %{value:,.0f}<br>%{percent}<extra></extra>",
                )
            )
            fig_donut.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#e2e8f0"),
                showlegend=True,
                legend=dict(orientation="h", y=-0.12),
                margin=dict(t=20, b=20, l=10, r=10),
                annotations=[
                    dict(
                        text=f"<b>{fmt_lkr(cat_data['total_transaction_expenses'])}</b><br><span style='font-size:11px'>Logged Tx</span>",
                        x=0.5,
                        y=0.5,
                        font_size=14,
                        showarrow=False,
                        font=dict(color="#f8fafc"),
                    )
                ],
            )
            st.plotly_chart(fig_donut, width='stretch')
        else:
            st.info("No transactions logged yet for this user.")

    with ch2:
        st.markdown("#### 50 / 30 / 20 Benchmark vs Actual")
        nvw = analysis_data["needs_vs_wants"]
        buckets = ["Needs", "Wants", "Savings"]
        actual_pcts = [nvw["needs_pct"], nvw["wants_pct"], nvw["savings_pct"]]
        ideal_pcts = [50.0, 30.0, 20.0]

        fig_bench = go.Figure(
            data=[
                go.Bar(
                    name="Actual %",
                    x=buckets,
                    y=actual_pcts,
                    text=[f"{v:.1f}%" for v in actual_pcts],
                    textposition="outside",
                    marker_color="#38bdf8",
                ),
                go.Bar(
                    name="50/30/20 Ideal %",
                    x=buckets,
                    y=ideal_pcts,
                    text=[f"{v:.0f}%" for v in ideal_pcts],
                    textposition="outside",
                    marker_color="rgba(148, 163, 184, 0.45)",
                ),
            ]
        )
        fig_bench.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            yaxis=dict(title="% of Monthly Income", gridcolor="rgba(148,163,184,0.12)"),
            xaxis=dict(title=""),
            legend=dict(orientation="h", y=1.12),
            margin=dict(t=35, b=20, l=10, r=10),
        )
        st.plotly_chart(fig_bench, width='stretch')

    st.divider()
    ch3, ch4 = st.columns([1.15, 0.85])

    with ch3:
        st.markdown("#### Monthly Cashflow Allocation")
        waterfall_labels = [
            "Monthly Income",
            "Logged Expenses",
            "Additional Recurring",
            "Savings Goal",
            "Free Buffer",
        ]
        waterfall_vals = [
            savings["monthly_income"],
            -savings["logged_transaction_expenses"],
            -savings["additional_recurring_not_in_transactions"],
            -savings["savings_goal"],
            savings["net_savings_after_all_commitments"] - savings["savings_goal"],
        ]
        fig_wf = go.Figure(
            go.Waterfall(
                orientation="v",
                measure=["absolute", "relative", "relative", "relative", "total"],
                x=waterfall_labels,
                y=waterfall_vals,
                text=[fmt_lkr(abs(v)) for v in waterfall_vals],
                textposition="outside",
                increasing=dict(marker=dict(color="#10b981")),
                decreasing=dict(marker=dict(color="#f43f5e")),
                totals=dict(marker=dict(color="#38bdf8")),
            )
        )
        fig_wf.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            yaxis=dict(title="LKR", gridcolor="rgba(148,163,184,0.12)"),
            margin=dict(t=25, b=20, l=10, r=10),
        )
        st.plotly_chart(fig_wf, width='stretch')

    with ch4:
        st.markdown("#### Automated Intelligence Insights")
        for ins in analysis_data["insights"]:
            st.markdown(f'<div class="insight-box">💡 {html.escape(ins)}</div>', unsafe_allow_html=True)

        if cat_data["categories"]:
            st.markdown("##### Category Drilldown")
            cat_names = [c["category"] for c in cat_data["categories"]]
            chosen_cat = st.selectbox("Inspect Category", options=cat_names)
            drill = compute_category_expenses(selected_uid, category=chosen_cat)
            st.caption(
                f"**{drill['matched_category']}**: {fmt_lkr(drill['category_total'])} "
                f"({drill['share_of_total_expenses_pct']}% of logged expenses)"
            )
            if drill["transactions"]:
                render_html_table(
                    ["Description", "Category", "Amount"],
                    [[t["description"], t["category"], fmt_lkr(t["amount"])] for t in drill["transactions"]],
                )

# ---------------------------------------------------------------------------
# TAB 3: AFFORDABILITY & BUDGET LAB
# ---------------------------------------------------------------------------
with tab_lab:
    lab_col1, lab_col2 = st.columns([1, 1.15])

    with lab_col1:
        st.markdown("#### ðŸ›ï¸ What-If Affordability Simulator")
        item_name = st.text_input("Item or Goal Name", value="Laptop Upgrade")
        item_cost = st.number_input(
            "Purchase Price (LKR)", min_value=500.0, value=45000.0, step=2500.0
        )
        payment_months = st.slider("Installment Plan (Months)", min_value=1, max_value=24, value=3)

        aff = compute_affordability(selected_uid, item_name, item_cost, payment_months)
        verdict = aff["verdict"]
        if verdict == "Comfortable":
            st.success(f"**{verdict}** — {aff['explanation']}")
        elif "Stretch" in verdict:
            st.warning(f"**{verdict}** — {aff['explanation']}")
        else:
            st.error(f"**{verdict}** — {aff['explanation']}")

        m1, m2 = st.columns(2)
        m1.metric("Monthly Payment", fmt_lkr(aff["monthly_installment"]))
        m2.metric("Post-Purchase Net Savings", fmt_lkr(aff["remaining_after_monthly_payment"]))

        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number+delta",
                value=aff["monthly_installment"],
                delta={
                    "reference": max(0.0, aff["free_buffer_above_goal"]),
                    "increasing": {"color": "#f43f5e"},
                    "decreasing": {"color": "#10b981"},
                },
                title={"text": "Monthly Cost vs Safe Surplus Buffer (LKR)"},
                gauge={
                    "axis": {
                        "range": [
                            0,
                            max(aff["net_available_savings"] * 1.3, aff["monthly_installment"] * 1.2, 10000),
                        ]
                    },
                    "bar": {"color": "#38bdf8"},
                    "steps": [
                        {"range": [0, max(0.0, aff["free_buffer_above_goal"])], "color": "rgba(16,185,129,0.28)"},
                        {
                            "range": [max(0.0, aff["free_buffer_above_goal"]), max(0.0, aff["net_available_savings"])],
                            "color": "rgba(251,191,36,0.28)",
                        },
                    ],
                },
            )
        )
        fig_gauge.update_layout(
            height=260,
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            margin=dict(t=45, b=10, l=20, r=20),
        )
        st.plotly_chart(fig_gauge, width='stretch')

        if st.button("🤖 Ask AI Advisor to Deep-Analyze This Purchase", width='stretch'):
            st.session_state.pending_prompt = (
                f"Can I afford {item_name} costing LKR {item_cost:,.0f} over {payment_months} month(s)? "
                "Check my available savings, fixed recurring bills, and give a recommendation."
            )
            st.info("Prompt queued! Switch to the **AI Financial Advisor** tab to view the live trace.")
            st.rerun()

    with lab_col2:
        st.markdown("#### 🎯 Smart Monthly Budget Planner")
        custom_goal = st.slider(
            "Target Monthly Savings (LKR)",
            min_value=0,
            max_value=int(max(5000, savings["monthly_income"] * 0.7)),
            value=int(min(savings["savings_goal"], savings["monthly_income"] * 0.7)),
            step=2500,
        )
        budget = compute_budget_plan(selected_uid, custom_savings_goal=float(custom_goal))

        b1, b2, b3 = st.columns(3)
        b1.metric("Target Savings", fmt_lkr(budget["target_savings"]))
        b2.metric("Fixed Unlogged Bills", fmt_lkr(budget["fixed_unlogged_recurring"]))
        b3.metric("Variable Spend Cap", fmt_lkr(budget["variable_spendable_budget"]))

        allocs = budget["category_allocations"]
        fig_b = go.Figure(
            data=[
                go.Bar(
                    name="Recommended Cap",
                    x=[a["category"] for a in allocs],
                    y=[a["recommended_cap"] for a in allocs],
                    marker_color="#10b981",
                ),
                go.Bar(
                    name="Current Actual",
                    x=[a["category"] for a in allocs],
                    y=[a["current_actual"] for a in allocs],
                    marker_color="#f59e0b",
                ),
            ]
        )
        fig_b.update_layout(
            barmode="group",
            height=300,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            yaxis=dict(title="LKR", gridcolor="rgba(148,163,184,0.12)"),
            xaxis=dict(title=""),
            legend=dict(title="", orientation="h", y=1.12),
            margin=dict(t=30, b=15, l=10, r=10),
        )
        st.plotly_chart(fig_b, width='stretch')

        render_html_table(
            ["Category", "Recommended Cap", "Current Spend", "Variance", "Status"],
            [
                [
                    a["category"],
                    fmt_lkr(a["recommended_cap"]),
                    fmt_lkr(a["current_actual"]),
                    fmt_lkr(a["difference"]),
                    a["status"],
                ]
                for a in allocs
            ],
        )

        export_payload = json.dumps(
            {
                "profile": active_user,
                "savings_metrics": savings,
                "spending_analysis": analysis_data,
                "budget_plan": budget,
            },
            indent=2,
        )
        st.download_button(
            "â¬‡️ Download Full Financial Report (JSON)",
            data=export_payload,
            file_name=f"finpulse_{active_user['name'].lower()}_report.json",
            mime="application/json",
            width='stretch',
        )

# ---------------------------------------------------------------------------
# TAB 4: TRANSACTIONS & RECURRING LEDGER
# ---------------------------------------------------------------------------
with tab_ledger:
    l_col1, l_col2 = st.columns([1.25, 1])

    with l_col1:
        st.markdown("#### 🧾 Logged Transactions")
        with st.form("add_tx_form", clear_on_submit=True):
            fc1, fc2, fc3 = st.columns([1.4, 1, 1])
            tx_desc = fc1.text_input("Description", placeholder="e.g., Supermarket Groceries")
            tx_cat = fc2.selectbox("Category", options=STANDARD_CATEGORIES)
            tx_amt = fc3.number_input("Amount (LKR)", min_value=50.0, value=2500.0, step=250.0)
            if st.form_submit_button("➕ Add Transaction", width='stretch'):
                if tx_desc.strip():
                    add_user_transaction(selected_uid, tx_desc, tx_cat, tx_amt)
                    st.success(f"Added {tx_desc} ({fmt_lkr(tx_amt)})!")
                    st.rerun()
                else:
                    st.warning("Enter a transaction description.")

        if transactions:
            all_cats = sorted({tx["category"] for tx in transactions})
            f_cat = st.multiselect("Filter by Category", options=all_cats, default=all_cats)
            filtered_rows = [
                [idx, tx["description"], tx["category"], fmt_lkr(tx["amount"])]
                for idx, tx in enumerate(transactions)
                if tx["category"] in f_cat
            ]
            render_html_table(["ID", "Description", "Category", "Amount"], filtered_rows)

            del_col1, del_col2 = st.columns([2, 1])
            with del_col1:
                del_idx = st.selectbox(
                    "Remove Transaction",
                    options=list(range(len(transactions))),
                    format_func=lambda i: f"#{i}: {transactions[i]['description']} ({transactions[i]['category']}) · {fmt_lkr(transactions[i]['amount'])}",
                )
            with del_col2:
                st.write("")
                st.write("")
                if st.button("ðŸ—‘️ Delete Tx", width='stretch'):
                    delete_user_transaction(selected_uid, del_idx)
                    st.rerun()

            csv_data = rows_to_csv(
                ["ID", "Description", "Category", "Amount_LKR"],
                [
                    [idx, tx["description"], tx["category"], tx["amount"]]
                    for idx, tx in enumerate(transactions)
                ],
            )
            st.download_button(
                "â¬‡️ Export Transactions CSV",
                data=csv_data,
                file_name=f"{active_user['name'].lower()}_transactions.csv",
                mime="text/csv",
            )
        else:
            st.info("No transactions yet. Add one above or ask the AI Agent in chat!")

    with l_col2:
        st.markdown("#### ðŸ” Recurring Monthly Commitments")
        with st.form("add_rec_form", clear_on_submit=True):
            rc1, rc2 = st.columns([1.4, 1])
            rec_name = rc1.text_input("Bill / Subscription", placeholder="e.g., Gym, Netflix, Rent")
            rec_amt = rc2.number_input("Monthly Amount (LKR)", min_value=100.0, value=3500.0, step=500.0)
            if st.form_submit_button("➕ Add Recurring Bill", width='stretch'):
                if rec_name.strip():
                    add_user_recurring(selected_uid, rec_name, rec_amt)
                    st.success(f"Added recurring expense: {rec_name} ({fmt_lkr(rec_amt)})")
                    st.rerun()
                else:
                    st.warning("Enter a recurring item name.")

        if recurring:
            unlogged_names = {i["name"] for i in savings["additional_recurring_items"]}
            rec_rows = [
                [
                    idx,
                    item["name"],
                    fmt_lkr(item["amount"]),
                    "Additional Fixed Bill"
                    if item["name"] in unlogged_names
                    else "Already in Transactions",
                ]
                for idx, item in enumerate(recurring)
            ]
            render_html_table(["ID", "Name", "Amount", "Status"], rec_rows)

            r_del1, r_del2 = st.columns([2, 1])
            with r_del1:
                rec_idx = st.selectbox(
                    "Remove Recurring Item",
                    options=list(range(len(recurring))),
                    format_func=lambda i: f"#{i}: {recurring[i]['name']} · {fmt_lkr(recurring[i]['amount'])}",
                )
            with r_del2:
                st.write("")
                st.write("")
                if st.button("ðŸ—‘️ Delete Bill", width='stretch'):
                    delete_user_recurring(selected_uid, rec_idx)
                    st.rerun()
        else:
            st.info("No recurring bills configured for this user.")

# ---------------------------------------------------------------------------
# TAB 5: ARCHITECTURE & API SHOWCASE
# ---------------------------------------------------------------------------
with tab_arch:
    st.markdown("#### System Architecture & Interview Technical Walkthrough")
    a1, a2, a3 = st.columns(3)
    with a1:
        st.markdown(
            """
<div class="arch-card">
    <h5 style="color:#6ee7b7;margin-top:0;">1. Presentation & API Layer</h5>
    <p style="font-size:0.88rem;color:#cbd5e1;">
        <strong>Streamlit Interactive UI</strong> (<code>app.py</code>) with Plotly financial telemetry, live affordability/budget simulators, and multi-turn chat.<br><br>
        <strong>FastAPI REST Service</strong> (<code>api.py</code>) exposing Swagger-documented endpoints (<code>/users</code>, <code>/dashboard</code>, <code>/agent/ask</code>) for external integrations.
    </p>
</div>
""",
            unsafe_allow_html=True,
        )
    with a2:
        st.markdown(
            """
<div class="arch-card">
    <h5 style="color:#7dd3fc;margin-top:0;">2. Agentic Reasoning Core</h5>
    <p style="font-size:0.88rem;color:#cbd5e1;">
        <strong>LangChain + LangGraph</strong> (<code>persoanl_finance_agent.py</code>) using <code>create_agent</code>, <code>InMemorySaver</code> thread memory, and <code>ToolRuntime[Context]</code> user isolation.<br><br>
        <strong>Structured Output</strong> enforced via <code>ToolStrategy(FinancialAnalysis)</code> Pydantic schema for deterministic UI rendering.
    </p>
</div>
""",
            unsafe_allow_html=True,
        )
    with a3:
        st.markdown(
            """
<div class="arch-card">
    <h5 style="color:#c4b5fd;margin-top:0;">3. Analytics & Persistence</h5>
    <p style="font-size:0.88rem;color:#cbd5e1;">
        <strong>Deterministic Finance Engine</strong> (<code>finance_store.py</code>) prevents LLM math hallucinations, deduplicates recurring bills vs logged transactions, and scores 50/30/20 health.<br><br>
        <strong>JSON Store</strong> (<code>data/finance_data.json</code>) persists edits across reloads with one-click demo reset.
    </p>
</div>
""",
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown("#### Registered LangChain Agent Tools (10/10 Implemented)")
    tools_inventory = [
        ["get_user_profile", "Fetch user's name, monthly income, and LKR savings goal via ToolRuntime[Context]"],
        ["get_transactions", "Retrieve all logged spending transactions for the active user"],
        ["calculate_total_expenses", "Compute logged spend, recurring obligations, and combined committed outflow"],
        ["get_category_expenses", "Filter a specific spending category or rank all categories with % shares"],
        ["calculate_savings", "Calculate net disposable savings, savings rate %, and goal gap/buffer"],
        ["analyze_spending", "Compute Needs vs Wants, 50/30/20 benchmark, largest tx, and 0-100 health score"],
        ["get_recurring_expenses", "Retrieve fixed monthly commitments (Rent, Internet, Phone, Gym, etc.)"],
        ["check_affordability", "Evaluate cash or installment purchase impact against savings goal"],
        ["create_budget", "Generate category-level LKR spending caps tailored to income & savings goal"],
        ["add_transaction_tool", "Log a new user expense directly from natural-language chat"],
    ]
    render_html_table(["Tool Name", "Purpose"], tools_inventory)

    st.markdown("#### FastAPI Endpoints (`uvicorn api:app --port 8000`)")
    st.code(
        """GET  /health
GET  /users                         POST /users                    PATCH /users/{user_id}
GET  /users/{user_id}/dashboard     POST /users/{user_id}/affordability
POST /users/{user_id}/transactions  DELETE /users/{user_id}/transactions/{index}
POST /users/{user_id}/recurring     DELETE /users/{user_id}/recurring/{index}
POST /agent/ask                     POST /reset""",
        language="text",
    )

