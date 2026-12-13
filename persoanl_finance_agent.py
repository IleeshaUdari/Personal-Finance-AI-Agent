from __future__ import annotations

import json
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain.tools import ToolRuntime, tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel, Field

from finance_store import (
    DEFAULT_RECURRING_EXPENSES as RECURRING_EXPENSES,
    DEFAULT_TRANSACTIONS as TRANSACTIONS,
    DEFAULT_USERS as USERS,
    add_user_transaction,
    compute_affordability,
    compute_budget_plan,
    compute_category_expenses,
    compute_savings_metrics,
    compute_spending_analysis,
    get_user,
    get_user_recurring,
    get_user_transactions,
)

load_dotenv()

AVAILABLE_MODELS = [
    "gpt-6-luna",
    "gpt-5.4-mini",
    "gpt-4o-mini",
    "gpt-4o",
]


@dataclass
class Context:
    user_id: str


@tool
def get_user_profile(runtime: ToolRuntime[Context]):
    """Get the current user's financial profile.

    Returns the user's name, monthly income, and savings goal in LKR.
    Use this tool whenever information about the current user is required.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    return {
        "user_id": runtime.context.user_id,
        "name": user["name"],
        "monthly_income": user["monthly_income"],
        "saving_goal": user["savings_goal"],
    }


@tool
def get_transactions(runtime: ToolRuntime[Context]):
    """Get all logged transactions for the current user.

    Returns transaction descriptions, categories, and amounts in LKR.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    transactions = get_user_transactions(runtime.context.user_id)
    if not transactions:
        return []
    return transactions


@tool
def calculate_total_expenses(runtime: ToolRuntime[Context]):
    """Calculate the total logged transaction expenses and recurring commitments for the current user."""
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    metrics = compute_savings_metrics(runtime.context.user_id)
    return {
        "logged_transaction_expenses": metrics["logged_transaction_expenses"],
        "recurring_expenses_total": metrics["recurring_expenses_total"],
        "additional_recurring_not_in_transactions": metrics[
            "additional_recurring_not_in_transactions"
        ],
        "committed_total_expenses": metrics["committed_total_expenses"],
    }


@tool
def get_category_expenses(
    runtime: ToolRuntime[Context], category: Optional[str] = None
):
    """Get expenses grouped by category, or inspect a specific expense category.

    Args:
        category: Optional category name (e.g., 'Food', 'Transport', 'Bills', 'Shopping', 'Entertainment').
                  If omitted, returns all categories ranked from highest to lowest.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    return compute_category_expenses(runtime.context.user_id, category=category)


@tool
def calculate_savings(runtime: ToolRuntime[Context]):
    """Calculate the user's remaining money after expenses, savings rate, and progress toward their savings goal."""
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    return compute_savings_metrics(runtime.context.user_id)


@tool
def analyze_spending(runtime: ToolRuntime[Context]):
    """Perform a comprehensive spending analysis including category breakdown, Needs vs Wants split,
    50/30/20 benchmark comparison, largest transaction, and financial health score.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    return compute_spending_analysis(runtime.context.user_id)


@tool
def get_recurring_expenses(runtime: ToolRuntime[Context]):
    """Get all recurring monthly expenses (such as Rent, Internet, Phone, Gym, Streaming)
    along with total recurring cost and percentage of monthly income.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    recurring = get_user_recurring(runtime.context.user_id)
    total = sum(float(item["amount"]) for item in recurring)
    income = float(user["monthly_income"])
    return {
        "recurring_expenses": recurring,
        "total_recurring_expenses": round(total, 2),
        "pct_of_monthly_income": round((total / income) * 100, 2) if income > 0 else 0.0,
    }


@tool
def check_affordability(
    runtime: ToolRuntime[Context],
    item_name: str,
    item_cost: float,
    payment_months: int = 1,
):
    """Evaluate whether the user can afford a purchase without jeopardizing fixed bills or savings goals.

    Args:
        item_name: Name of the item or goal being evaluated (e.g., 'Laptop', 'Phone').
        item_cost: Total price in Sri Lankan Rupees (LKR).
        payment_months: Number of monthly installments (default 1 for lump-sum cash purchase).
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    return compute_affordability(
        runtime.context.user_id,
        item_name=item_name,
        item_cost=item_cost,
        payment_months=payment_months,
    )


@tool
def create_budget(
    runtime: ToolRuntime[Context], custom_savings_goal: Optional[float] = None
):
    """Create a personalized monthly LKR budget plan based on income, savings goal, recurring commitments,
    and historical spending categories.

    Args:
        custom_savings_goal: Optional target monthly savings override in LKR.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    return compute_budget_plan(
        runtime.context.user_id, custom_savings_goal=custom_savings_goal
    )


@tool
def add_transaction_tool(
    runtime: ToolRuntime[Context],
    description: str,
    category: str,
    amount: float,
):
    """Log a new expense transaction for the current user when the user asks to record or add spending.

    Args:
        description: Short description of the expense (e.g., 'Coffee', 'Uber Ride').
        category: Category such as 'Food', 'Transport', 'Bills', 'Shopping', 'Entertainment', 'Health', or 'Other'.
        amount: Expense amount in LKR.
    """
    user = get_user(runtime.context.user_id)
    if user is None:
        return {"error": "User not found"}
    entry = add_user_transaction(
        runtime.context.user_id,
        description=description,
        category=category,
        amount=amount,
    )
    updated = compute_savings_metrics(runtime.context.user_id)
    return {"added_transaction": entry, "updated_metrics": updated}


ALL_TOOLS = [
    get_user_profile,
    get_transactions,
    calculate_total_expenses,
    get_category_expenses,
    calculate_savings,
    analyze_spending,
    get_recurring_expenses,
    check_affordability,
    create_budget,
    add_transaction_tool,
]


class FinancialAnalysis(BaseModel):
    request_type: str = Field(description="Type of financial assistance request")
    user_name: str = Field(description="Name of the user")
    summary: str = Field(
        description="Clear, insightful summary of the financial analysis in LKR"
    )
    monthly_income: float
    total_expenses: float
    available_savings: float
    savings_percentage: float
    highest_expense_category: str
    recommendations: List[str] = Field(
        description="Actionable, tailored financial recommendations"
    )
    affordability_verdict: Optional[str] = Field(
        default=None,
        description="Verdict if the user asked an affordability question (e.g. Comfortable, Stretch, Not Affordable Now)",
    )
    budget_highlights: List[str] = Field(
        default_factory=list,
        description="Key budget allocations or category caps if a budget was requested",
    )
    financial_health_score: Optional[int] = Field(
        default=None,
        description="0-100 financial health score when spending analysis is performed",
    )


SYSTEM_PROMPT = """
You are FinPulse AI, an expert Personal Finance Assistant for Sri Lankan users.

Your job is to help users understand, optimize, and manage their personal finances using real data from your tools:
    - User profile (get_user_profile)
    - Transactions (get_transactions, add_transaction_tool)
    - Total expenses (calculate_total_expenses)
    - Category expenses (get_category_expenses)
    - Savings & goal progress (calculate_savings)
    - Deep spending analysis & health score (analyze_spending)
    - Recurring monthly commitments (get_recurring_expenses)
    - Affordability evaluation (check_affordability)
    - Personalized budget creation (create_budget)

IMPORTANT RULES:
1. Never invent or guess financial numbers. Always retrieve real user data via tools.
2. Do not perform financial calculations manually when a calculation tool exists.
3. Call multiple tools whenever needed to build a complete answer.
4. If the user asks about their overall finances or total spending, call calculate_savings and analyze_spending (or get_category_expenses) so you report accurate income, expenses, recurring obligations, savings, and highest category.
5. If the user asks about a specific category, use get_category_expenses with that category name.
6. If the user asks about recurring expenses, subscriptions, or fixed bills, use get_recurring_expenses.
7. If the user asks whether they can afford something, call calculate_savings and check_affordability with the item name, cost, and optional installment months.
8. If the user asks for a budget, call get_user_profile and create_budget.
9. If the user asks to log/add/record a new expense, call add_transaction_tool and then summarize their updated financial state.
10. Always keep structured fields consistent: set `total_expenses` to `committed_total_expenses`, `available_savings` to `net_savings_after_all_commitments`, and `savings_percentage` to the net savings percentage so `monthly_income - total_expenses == available_savings`. Explain clearly when some recurring bills (e.g. Internet/Phone) overlap with logged transactions vs additional recurring bills (e.g. Rent). Express all currency values in Sri Lankan Rupees (LKR).
11. Return the final response using the required structured output format.
"""

_CHECKPOINTER = InMemorySaver()
_AGENTS_BY_MODEL: Dict[str, Any] = {}


def get_agent(model_name: str = "gpt-6-luna"):
    if model_name not in _AGENTS_BY_MODEL:
        llm = ChatOpenAI(
            model=model_name,
            max_tokens=16000,
            use_responses_api=True,
        )
        _AGENTS_BY_MODEL[model_name] = create_agent(
            model=llm,
            system_prompt=SYSTEM_PROMPT,
            tools=ALL_TOOLS,
            context_schema=Context,
            response_format=ToolStrategy(FinancialAnalysis),
            checkpointer=_CHECKPOINTER,
        )
    return _AGENTS_BY_MODEL[model_name]


agent = get_agent("gpt-6-luna")


def _extract_tool_trace(messages: List[Any], start_idx: int) -> List[Dict[str, Any]]:
    """Extract tool calls and matching tool outputs from the latest conversation turn."""
    recent = messages[start_idx:]
    tool_outputs: Dict[str, str] = {}

    for msg in recent:
        msg_type = getattr(msg, "type", None)
        if msg_type == "tool":
            tc_id = getattr(msg, "tool_call_id", None)
            content = getattr(msg, "content", "")
            if tc_id:
                tool_outputs[tc_id] = (
                    content if isinstance(content, str) else json.dumps(content, indent=2)
                )

    trace: List[Dict[str, Any]] = []
    for msg in recent:
        tool_calls = getattr(msg, "tool_calls", None)
        if not tool_calls:
            continue
        for tc in tool_calls:
            name = tc.get("name", "")
            # Exclude internal structured-output submission tool from user-facing tool trace
            if name == "FinancialAnalysis":
                continue
            tc_id = tc.get("id", "")
            raw_out = tool_outputs.get(tc_id, "")
            try:
                parsed_out = json.loads(raw_out) if raw_out else raw_out
            except (json.JSONDecodeError, TypeError):
                parsed_out = raw_out
            trace.append(
                {
                    "tool_name": name,
                    "args": tc.get("args", {}),
                    "output": parsed_out,
                }
            )
    return trace


def ask_detailed(
    question: str,
    user_id: str,
    thread_id: str,
    model_name: str = "gpt-6-luna",
) -> Dict[str, Any]:
    active_agent = get_agent(model_name)
    config = {"configurable": {"thread_id": thread_id}}

    try:
        prev_state = active_agent.get_state(config)
        prev_len = len(prev_state.values.get("messages", [])) if prev_state and prev_state.values else 0
    except Exception:
        prev_len = 0

    started = time.perf_counter()
    result = active_agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config=config,
        context=Context(user_id=str(user_id)),
    )
    elapsed = round(time.perf_counter() - started, 2)

    messages = result.get("messages", [])
    tool_trace = _extract_tool_trace(messages, prev_len)
    structured: FinancialAnalysis = result["structured_response"]

    return {
        "analysis": structured,
        "tool_trace": tool_trace,
        "latency_seconds": elapsed,
        "model_used": model_name,
    }


def ask(question: str, user_id: str, thread_id: str) -> FinancialAnalysis:
    return ask_detailed(question, user_id, thread_id)["analysis"]


if __name__ == "__main__":
    output = ask_detailed(
        "Give me a complete spending analysis and tell me if I can afford a 25000 LKR phone.",
        "1",
        "amal-finance",
    )
    print(output["analysis"].model_dump_json(indent=2))
    print("\nTools called:", [t["tool_name"] for t in output["tool_trace"]])
