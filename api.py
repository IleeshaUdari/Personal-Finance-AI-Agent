from __future__ import annotations

from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from finance_store import (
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
    get_user,
    get_user_recurring,
    get_user_transactions,
    list_users,
    reset_to_defaults,
    update_user_profile,
)
from persoanl_finance_agent import AVAILABLE_MODELS, ask_detailed

app = FastAPI(
    title="FinPulse AI - Personal Finance Agent API",
    description="REST API powering the LangChain/LangGraph Personal Finance Assistant and Analytics Engine.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class CreateUserRequest(BaseModel):
    name: str = Field(..., min_length=1)
    monthly_income: float = Field(..., gt=0)
    savings_goal: float = Field(..., ge=0)


class UpdateUserRequest(BaseModel):
    name: Optional[str] = None
    monthly_income: Optional[float] = Field(default=None, gt=0)
    savings_goal: Optional[float] = Field(default=None, ge=0)


class TransactionRequest(BaseModel):
    description: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)


class RecurringRequest(BaseModel):
    name: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)


class AffordabilityRequest(BaseModel):
    item_name: str = Field(..., min_length=1)
    item_cost: float = Field(..., gt=0)
    payment_months: int = Field(default=1, ge=1, le=60)


class AgentAskRequest(BaseModel):
    question: str = Field(..., min_length=1)
    user_id: str = Field(...)
    thread_id: Optional[str] = None
    model_name: str = Field(default="gpt-6-luna")


@app.get("/health")
def health_check():
    return {"status": "ok", "available_models": AVAILABLE_MODELS}


@app.get("/users")
def api_list_users():
    return {"users": list_users()}


@app.post("/users")
def api_create_user(payload: CreateUserRequest):
    user_id = create_user(
        name=payload.name,
        monthly_income=payload.monthly_income,
        savings_goal=payload.savings_goal,
    )
    return {"user_id": user_id, "user": get_user(user_id)}


@app.patch("/users/{user_id}")
def api_update_user(user_id: str, payload: UpdateUserRequest):
    updated = update_user_profile(
        user_id,
        name=payload.name,
        monthly_income=payload.monthly_income,
        savings_goal=payload.savings_goal,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user_id, "user": updated}


@app.get("/users/{user_id}/dashboard")
def api_user_dashboard(user_id: str):
    user = get_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "profile": user,
        "savings": compute_savings_metrics(user_id),
        "categories": compute_category_expenses(user_id),
        "analysis": compute_spending_analysis(user_id),
        "transactions": get_user_transactions(user_id),
        "recurring_expenses": get_user_recurring(user_id),
        "budget_plan": compute_budget_plan(user_id),
    }


@app.post("/users/{user_id}/transactions")
def api_add_transaction(user_id: str, payload: TransactionRequest):
    if get_user(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    entry = add_user_transaction(
        user_id, payload.description, payload.category, payload.amount
    )
    return {"transaction": entry, "savings": compute_savings_metrics(user_id)}


@app.delete("/users/{user_id}/transactions/{index}")
def api_delete_transaction(user_id: str, index: int):
    if get_user(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    if not delete_user_transaction(user_id, index):
        raise HTTPException(status_code=404, detail="Transaction index not found")
    return {"deleted": True, "savings": compute_savings_metrics(user_id)}


@app.post("/users/{user_id}/recurring")
def api_add_recurring(user_id: str, payload: RecurringRequest):
    if get_user(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    entry = add_user_recurring(user_id, payload.name, payload.amount)
    return {"recurring_expense": entry, "savings": compute_savings_metrics(user_id)}


@app.delete("/users/{user_id}/recurring/{index}")
def api_delete_recurring(user_id: str, index: int):
    if get_user(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    if not delete_user_recurring(user_id, index):
        raise HTTPException(status_code=404, detail="Recurring index not found")
    return {"deleted": True, "savings": compute_savings_metrics(user_id)}


@app.post("/users/{user_id}/affordability")
def api_check_affordability(user_id: str, payload: AffordabilityRequest):
    if get_user(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return compute_affordability(
        user_id,
        item_name=payload.item_name,
        item_cost=payload.item_cost,
        payment_months=payload.payment_months,
    )


@app.post("/agent/ask")
def api_agent_ask(payload: AgentAskRequest):
    if get_user(payload.user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    thread_id = payload.thread_id or f"user-{payload.user_id}-api"
    result = ask_detailed(
        question=payload.question,
        user_id=payload.user_id,
        thread_id=thread_id,
        model_name=payload.model_name,
    )
    return {
        "analysis": result["analysis"].model_dump(),
        "tool_trace": result["tool_trace"],
        "latency_seconds": result["latency_seconds"],
        "model_used": result["model_used"],
    }


@app.post("/reset")
def api_reset():
    reset_to_defaults()
    return {"status": "reset_complete"}
