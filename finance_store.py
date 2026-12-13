from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

DATA_FILE = Path(__file__).resolve().parent / "data" / "finance_data.json"

DEFAULT_USERS: Dict[str, Dict[str, Any]] = {
    "1": {"name": "Amal", "monthly_income": 100000, "savings_goal": 20000},
    "2": {"name": "Nimal", "monthly_income": 150000, "savings_goal": 30000},
    "3": {"name": "Kasun", "monthly_income": 85000, "savings_goal": 15000},
    "4": {"name": "Sahan", "monthly_income": 120000, "savings_goal": 25000},
    "5": {"name": "Tharindu", "monthly_income": 180000, "savings_goal": 40000},
    "6": {"name": "Dilan", "monthly_income": 95000, "savings_goal": 18000},
    "7": {"name": "Kavindu", "monthly_income": 135000, "savings_goal": 28000},
    "8": {"name": "Ravindu", "monthly_income": 200000, "savings_goal": 50000},
}

DEFAULT_TRANSACTIONS: Dict[str, List[Dict[str, Any]]] = {
    "1": [
        {"description": "Food", "category": "Food", "amount": 15000},
        {"description": "Train and Bus", "category": "Transport", "amount": 8000},
        {"description": "Internet Bill", "category": "Bills", "amount": 5000},
        {"description": "Phone Bill", "category": "Bills", "amount": 3000},
        {"description": "Clothes", "category": "Shopping", "amount": 12000},
        {"description": "Entertainment", "category": "Entertainment", "amount": 5000},
    ],
    "2": [
        {"description": "Food", "category": "Food", "amount": 20000},
        {"description": "Fuel", "category": "Transport", "amount": 15000},
        {"description": "Electricity Bill", "category": "Bills", "amount": 8000},
        {"description": "Shopping", "category": "Shopping", "amount": 10000},
        {"description": "Dining Out", "category": "Food", "amount": 7000},
    ],
    "3": [
        {"description": "Groceries", "category": "Food", "amount": 12000},
        {"description": "Bus Fare", "category": "Transport", "amount": 6000},
        {"description": "Water Bill", "category": "Bills", "amount": 2500},
        {"description": "Mobile Bill", "category": "Bills", "amount": 2000},
        {"description": "Shoes", "category": "Shopping", "amount": 7500},
        {"description": "Movies", "category": "Entertainment", "amount": 3000},
    ],
    "4": [
        {"description": "Food", "category": "Food", "amount": 18000},
        {"description": "Fuel", "category": "Transport", "amount": 12000},
        {"description": "Electricity Bill", "category": "Bills", "amount": 6000},
        {"description": "Internet Bill", "category": "Bills", "amount": 4500},
        {"description": "Clothes", "category": "Shopping", "amount": 9000},
        {"description": "Gaming", "category": "Entertainment", "amount": 5000},
    ],
    "5": [
        {"description": "Groceries", "category": "Food", "amount": 16000},
        {"description": "Train Fare", "category": "Transport", "amount": 5000},
        {"description": "Phone Bill", "category": "Bills", "amount": 2500},
        {"description": "Internet Bill", "category": "Bills", "amount": 4000},
        {"description": "Books", "category": "Shopping", "amount": 6000},
        {"description": "Restaurant", "category": "Food", "amount": 8000},
    ],
    "6": [
        {"description": "Food", "category": "Food", "amount": 14000},
        {"description": "Fuel", "category": "Transport", "amount": 10000},
        {"description": "Water Bill", "category": "Bills", "amount": 2000},
        {"description": "Electricity Bill", "category": "Bills", "amount": 5500},
        {"description": "Clothes", "category": "Shopping", "amount": 8500},
        {"description": "Cinema", "category": "Entertainment", "amount": 3500},
    ],
    "7": [
        {"description": "Groceries", "category": "Food", "amount": 22000},
        {"description": "Bus and Train", "category": "Transport", "amount": 7000},
        {"description": "Internet Bill", "category": "Bills", "amount": 5000},
        {"description": "Phone Bill", "category": "Bills", "amount": 3000},
        {"description": "Electronics", "category": "Shopping", "amount": 15000},
        {"description": "Entertainment", "category": "Entertainment", "amount": 6000},
    ],
    "8": [
        {"description": "Food", "category": "Food", "amount": 25000},
        {"description": "Fuel", "category": "Transport", "amount": 18000},
        {"description": "Electricity Bill", "category": "Bills", "amount": 9000},
        {"description": "Internet Bill", "category": "Bills", "amount": 6000},
        {"description": "Shopping", "category": "Shopping", "amount": 20000},
        {"description": "Travel", "category": "Entertainment", "amount": 10000},
    ],
}

DEFAULT_RECURRING_EXPENSES: Dict[str, List[Dict[str, Any]]] = {
    "1": [
        {"name": "Internet", "amount": 5000},
        {"name": "Phone", "amount": 3000},
        {"name": "Rent", "amount": 20000},
    ],
    "2": [
        {"name": "Rent", "amount": 30000},
        {"name": "Internet", "amount": 5000},
    ],
    "3": [
        {"name": "Rent", "amount": 18000},
        {"name": "Internet", "amount": 4500},
        {"name": "Phone", "amount": 2500},
    ],
    "4": [
        {"name": "Rent", "amount": 25000},
        {"name": "Internet", "amount": 5000},
        {"name": "Phone", "amount": 3000},
    ],
    "5": [
        {"name": "Rent", "amount": 35000},
        {"name": "Internet", "amount": 6000},
        {"name": "Phone", "amount": 3500},
    ],
    "6": [
        {"name": "Rent", "amount": 22000},
        {"name": "Internet", "amount": 4500},
        {"name": "Phone", "amount": 2500},
    ],
    "7": [
        {"name": "Rent", "amount": 28000},
        {"name": "Internet", "amount": 5500},
        {"name": "Phone", "amount": 3000},
        {"name": "Gym", "amount": 4000},
    ],
    "8": [
        {"name": "Rent", "amount": 40000},
        {"name": "Internet", "amount": 6000},
        {"name": "Phone", "amount": 3500},
        {"name": "Streaming", "amount": 2500},
    ],
}

STANDARD_CATEGORIES = [
    "Food",
    "Transport",
    "Bills",
    "Shopping",
    "Entertainment",
    "Health",
    "Education",
    "Other",
]

ESSENTIAL_CATEGORIES = {"food", "transport", "bills", "health", "education", "rent"}
DISCRETIONARY_CATEGORIES = {"shopping", "entertainment", "travel", "other", "gym", "streaming"}


def _build_default_state() -> Dict[str, Any]:
    return {
        "users": copy.deepcopy(DEFAULT_USERS),
        "transactions": copy.deepcopy(DEFAULT_TRANSACTIONS),
        "recurring_expenses": copy.deepcopy(DEFAULT_RECURRING_EXPENSES),
    }


def _load_state() -> Dict[str, Any]:
    if DATA_FILE.exists():
        try:
            with DATA_FILE.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
            if (
                isinstance(data, dict)
                and "users" in data
                and "transactions" in data
                and "recurring_expenses" in data
            ):
                return data
        except (json.JSONDecodeError, OSError):
            pass
    state = _build_default_state()
    _save_state(state)
    return state


def _save_state(state: Dict[str, Any]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2)


def reset_to_defaults() -> Dict[str, Any]:
    """Restore all users, transactions, and recurring expenses to seed defaults."""
    state = _build_default_state()
    _save_state(state)
    return state


def list_users() -> Dict[str, Dict[str, Any]]:
    return _load_state()["users"]


def get_user(user_id: str) -> Optional[Dict[str, Any]]:
    return _load_state()["users"].get(str(user_id))


def create_user(name: str, monthly_income: float, savings_goal: float) -> str:
    state = _load_state()
    numeric_ids = [int(k) for k in state["users"] if k.isdigit()]
    new_id = str(max(numeric_ids, default=0) + 1)
    state["users"][new_id] = {
        "name": name.strip(),
        "monthly_income": float(monthly_income),
        "savings_goal": float(savings_goal),
    }
    state["transactions"][new_id] = []
    state["recurring_expenses"][new_id] = []
    _save_state(state)
    return new_id


def update_user_profile(
    user_id: str,
    name: Optional[str] = None,
    monthly_income: Optional[float] = None,
    savings_goal: Optional[float] = None,
) -> Optional[Dict[str, Any]]:
    state = _load_state()
    user = state["users"].get(str(user_id))
    if user is None:
        return None
    if name is not None and name.strip():
        user["name"] = name.strip()
    if monthly_income is not None:
        user["monthly_income"] = float(monthly_income)
    if savings_goal is not None:
        user["savings_goal"] = float(savings_goal)
    _save_state(state)
    return user


def get_user_transactions(user_id: str) -> List[Dict[str, Any]]:
    return _load_state()["transactions"].get(str(user_id), [])


def add_user_transaction(
    user_id: str, description: str, category: str, amount: float
) -> Dict[str, Any]:
    state = _load_state()
    uid = str(user_id)
    if uid not in state["users"]:
        raise ValueError(f"User {uid} not found")
    entry = {
        "description": description.strip(),
        "category": category.strip() or "Other",
        "amount": round(float(amount), 2),
    }
    state["transactions"].setdefault(uid, []).append(entry)
    _save_state(state)
    return entry


def delete_user_transaction(user_id: str, index: int) -> bool:
    state = _load_state()
    txs = state["transactions"].get(str(user_id), [])
    if 0 <= index < len(txs):
        txs.pop(index)
        _save_state(state)
        return True
    return False


def get_user_recurring(user_id: str) -> List[Dict[str, Any]]:
    return _load_state()["recurring_expenses"].get(str(user_id), [])


def add_user_recurring(user_id: str, name: str, amount: float) -> Dict[str, Any]:
    state = _load_state()
    uid = str(user_id)
    if uid not in state["users"]:
        raise ValueError(f"User {uid} not found")
    entry = {"name": name.strip(), "amount": round(float(amount), 2)}
    state["recurring_expenses"].setdefault(uid, []).append(entry)
    _save_state(state)
    return entry


def delete_user_recurring(user_id: str, index: int) -> bool:
    state = _load_state()
    items = state["recurring_expenses"].get(str(user_id), [])
    if 0 <= index < len(items):
        items.pop(index)
        _save_state(state)
        return True
    return False


def _is_recurring_already_logged(
    recurring_item: Dict[str, Any], transactions: List[Dict[str, Any]]
) -> bool:
    """Detect whether a recurring commitment already appears in logged transactions."""
    rec_name = recurring_item["name"].strip().lower()
    rec_amount = float(recurring_item["amount"])
    for tx in transactions:
        desc = tx["description"].strip().lower()
        tx_amount = float(tx["amount"])
        if rec_name in desc and abs(tx_amount - rec_amount) < 1e-6:
            return True
    return False


def compute_category_expenses(
    user_id: str, category: Optional[str] = None
) -> Dict[str, Any]:
    transactions = get_user_transactions(user_id)
    totals: Dict[str, float] = {}
    items_by_category: Dict[str, List[Dict[str, Any]]] = {}

    for tx in transactions:
        cat = tx["category"]
        totals[cat] = totals.get(cat, 0.0) + float(tx["amount"])
        items_by_category.setdefault(cat, []).append(tx)

    grand_total = sum(totals.values())
    sorted_totals = dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))
    breakdown = [
        {
            "category": cat,
            "amount": round(amt, 2),
            "percentage": round((amt / grand_total) * 100, 2) if grand_total > 0 else 0.0,
            "transaction_count": len(items_by_category[cat]),
        }
        for cat, amt in sorted_totals.items()
    ]

    if category:
        target = category.strip().lower()
        matched_key = next(
            (cat for cat in sorted_totals if cat.lower() == target), None
        )
        matched_amt = sorted_totals.get(matched_key, 0.0) if matched_key else 0.0
        return {
            "requested_category": category,
            "matched_category": matched_key or category,
            "category_total": round(matched_amt, 2),
            "share_of_total_expenses_pct": (
                round((matched_amt / grand_total) * 100, 2) if grand_total > 0 else 0.0
            ),
            "transactions": items_by_category.get(matched_key, []) if matched_key else [],
            "all_categories_breakdown": breakdown,
        }

    return {
        "total_transaction_expenses": round(grand_total, 2),
        "highest_category": breakdown[0]["category"] if breakdown else "None",
        "categories": breakdown,
    }


def compute_savings_metrics(user_id: str) -> Dict[str, Any]:
    user = get_user(user_id)
    if user is None:
        raise ValueError(f"User {user_id} not found")

    transactions = get_user_transactions(user_id)
    recurring = get_user_recurring(user_id)

    income = float(user["monthly_income"])
    savings_goal = float(user["savings_goal"])
    tx_total = sum(float(tx["amount"]) for tx in transactions)
    recurring_total = sum(float(item["amount"]) for item in recurring)

    unlogged_recurring = [
        item for item in recurring if not _is_recurring_already_logged(item, transactions)
    ]
    unlogged_recurring_total = sum(float(item["amount"]) for item in unlogged_recurring)

    committed_total = tx_total + unlogged_recurring_total
    available_savings = income - tx_total
    net_savings_after_recurring = income - committed_total

    savings_pct = (available_savings / income) * 100 if income > 0 else 0.0
    net_savings_pct = (
        (net_savings_after_recurring / income) * 100 if income > 0 else 0.0
    )
    goal_gap = max(0.0, savings_goal - net_savings_after_recurring)

    return {
        "user_id": str(user_id),
        "user_name": user["name"],
        "monthly_income": round(income, 2),
        "savings_goal": round(savings_goal, 2),
        "logged_transaction_expenses": round(tx_total, 2),
        "recurring_expenses_total": round(recurring_total, 2),
        "additional_recurring_not_in_transactions": round(unlogged_recurring_total, 2),
        "additional_recurring_items": unlogged_recurring,
        "committed_total_expenses": round(committed_total, 2),
        "available_savings_before_unlogged_recurring": round(available_savings, 2),
        "net_savings_after_all_commitments": round(net_savings_after_recurring, 2),
        "savings_percentage": round(net_savings_pct, 2),
        "meets_savings_goal": net_savings_after_recurring >= savings_goal,
        "goal_gap": round(goal_gap, 2),
        "free_buffer_after_goal": round(
            max(0.0, net_savings_after_recurring - savings_goal), 2
        ),
    }


def compute_spending_analysis(user_id: str) -> Dict[str, Any]:
    savings = compute_savings_metrics(user_id)
    cat_data = compute_category_expenses(user_id)
    transactions = get_user_transactions(user_id)
    recurring = get_user_recurring(user_id)

    income = savings["monthly_income"]
    needs_total = 0.0
    wants_total = 0.0

    for tx in transactions:
        cat_lower = tx["category"].strip().lower()
        amt = float(tx["amount"])
        if cat_lower in ESSENTIAL_CATEGORIES:
            needs_total += amt
        else:
            wants_total += amt

    for item in savings["additional_recurring_items"]:
        name_lower = item["name"].strip().lower()
        amt = float(item["amount"])
        if name_lower in {"gym", "streaming"}:
            wants_total += amt
        else:
            needs_total += amt

    needs_pct = round((needs_total / income) * 100, 1) if income > 0 else 0.0
    wants_pct = round((wants_total / income) * 100, 1) if income > 0 else 0.0
    savings_pct = max(0.0, round(savings["savings_percentage"], 1))

    largest_tx = (
        max(transactions, key=lambda x: float(x["amount"])) if transactions else None
    )

    # Financial health score (0-100)
    score = 50
    if savings["meets_savings_goal"]:
        score += 20
    elif savings["net_savings_after_all_commitments"] > 0:
        score += 8
    else:
        score -= 20

    if net_pct := savings["savings_percentage"]:
        if net_pct >= 25:
            score += 15
        elif net_pct >= 20:
            score += 10
        elif net_pct >= 10:
            score += 4

    if needs_pct <= 50:
        score += 10
    elif needs_pct > 65:
        score -= 8

    if wants_pct <= 25:
        score += 5
    elif wants_pct > 35:
        score -= 10

    health_score = max(0, min(100, int(round(score))))
    health_label = (
        "Excellent"
        if health_score >= 80
        else "Healthy"
        if health_score >= 65
        else "Needs Attention"
        if health_score >= 45
        else "At Risk"
    )

    insights: List[str] = []
    if cat_data["categories"]:
        top = cat_data["categories"][0]
        insights.append(
            f"Highest transaction category is {top['category']} at LKR {top['amount']:,.0f} ({top['percentage']}% of logged expenses)."
        )
    if savings["additional_recurring_not_in_transactions"] > 0:
        unlogged_names = ", ".join(i["name"] for i in savings["additional_recurring_items"])
        insights.append(
            f"Additional fixed recurring commitments ({unlogged_names}) add LKR {savings['additional_recurring_not_in_transactions']:,.0f} beyond logged transactions."
        )
    if savings["meets_savings_goal"]:
        insights.append(
            f"On track for LKR {savings['savings_goal']:,.0f} savings goal with LKR {savings['free_buffer_after_goal']:,.0f} extra buffer."
        )
    else:
        insights.append(
            f"Short of LKR {savings['savings_goal']:,.0f} savings goal by LKR {savings['goal_gap']:,.0f} after fixed commitments."
        )
    if wants_pct > 30:
        insights.append(
            f"Discretionary spending is {wants_pct}% of income (above the 30% benchmark)."
        )

    return {
        "user_name": savings["user_name"],
        "monthly_income": income,
        "transaction_expenses": savings["logged_transaction_expenses"],
        "recurring_expenses_total": savings["recurring_expenses_total"],
        "committed_total_expenses": savings["committed_total_expenses"],
        "net_savings_after_recurring": savings["net_savings_after_all_commitments"],
        "highest_expense_category": cat_data["highest_category"],
        "category_breakdown": cat_data["categories"],
        "largest_transaction": largest_tx,
        "recurring_count": len(recurring),
        "needs_vs_wants": {
            "needs_amount": round(needs_total, 2),
            "needs_pct": needs_pct,
            "wants_amount": round(wants_total, 2),
            "wants_pct": wants_pct,
            "savings_pct": savings_pct,
        },
        "financial_health_score": health_score,
        "health_label": health_label,
        "insights": insights,
    }


def compute_affordability(
    user_id: str,
    item_name: str,
    item_cost: float,
    payment_months: int = 1,
) -> Dict[str, Any]:
    savings = compute_savings_metrics(user_id)
    months = max(1, int(payment_months))
    cost = max(0.0, float(item_cost))
    monthly_installment = round(cost / months, 2)

    net_avail = savings["net_savings_after_all_commitments"]
    goal = savings["savings_goal"]
    buffer_above_goal = net_avail - goal

    can_afford_cash = cost <= net_avail
    can_afford_without_breaking_goal = monthly_installment <= buffer_above_goal
    can_afford_installment_raw = monthly_installment <= net_avail

    if can_afford_without_breaking_goal:
        verdict = "Comfortable"
        explanation = (
            f"Yes, {item_name} (LKR {monthly_installment:,.0f}/mo) fits within your "
            f"LKR {buffer_above_goal:,.0f} surplus above your LKR {goal:,.0f} savings goal."
        )
    elif can_afford_installment_raw:
        verdict = "Stretch (Impacts Savings Goal)"
        shortfall = round(monthly_installment - max(0.0, buffer_above_goal), 2)
        explanation = (
            f"Affordable from monthly cashflow (LKR {net_avail:,.0f} available), "
            f"but it reduces your savings goal by LKR {shortfall:,.0f}/mo."
        )
    else:
        verdict = "Not Affordable Now"
        months_needed = (
            round(cost / buffer_above_goal, 1) if buffer_above_goal > 0 else None
        )
        explanation = (
            f"LKR {monthly_installment:,.0f}/mo exceeds your net available savings of "
            f"LKR {net_avail:,.0f}."
            + (
                f" Saving your surplus of LKR {buffer_above_goal:,.0f}/mo would take ~{months_needed} months."
                if months_needed
                else " Reduce discretionary expenses or spread over more months first."
            )
        )

    return {
        "item_name": item_name,
        "item_cost": round(cost, 2),
        "payment_months": months,
        "monthly_installment": monthly_installment,
        "net_available_savings": net_avail,
        "savings_goal": goal,
        "free_buffer_above_goal": round(buffer_above_goal, 2),
        "can_afford_cash": can_afford_cash,
        "can_afford_without_breaking_goal": can_afford_without_breaking_goal,
        "remaining_after_monthly_payment": round(net_avail - monthly_installment, 2),
        "verdict": verdict,
        "explanation": explanation,
    }


def compute_budget_plan(
    user_id: str, custom_savings_goal: Optional[float] = None
) -> Dict[str, Any]:
    savings = compute_savings_metrics(user_id)
    cat_data = compute_category_expenses(user_id)
    income = savings["monthly_income"]
    target_savings = (
        float(custom_savings_goal)
        if custom_savings_goal is not None
        else savings["savings_goal"]
    )

    spendable_budget = max(0.0, income - target_savings)
    unlogged_fixed = savings["additional_recurring_not_in_transactions"]
    variable_budget = max(0.0, spendable_budget - unlogged_fixed)

    actual_by_cat = {
        c["category"]: c["amount"] for c in cat_data["categories"]
    }
    actual_total = sum(actual_by_cat.values())

    # Allocate variable budget proportionally with gentle capping on discretionary items
    weights = {"Food": 0.35, "Transport": 0.18, "Bills": 0.22, "Shopping": 0.15, "Entertainment": 0.10}
    for cat in actual_by_cat:
        if cat not in weights:
            weights[cat] = 0.08
    total_weight = sum(weights.values())

    allocations = []
    for cat, w in weights.items():
        recommended = round((w / total_weight) * variable_budget, 2)
        actual = round(actual_by_cat.get(cat, 0.0), 2)
        allocations.append(
            {
                "category": cat,
                "recommended_cap": recommended,
                "current_actual": actual,
                "difference": round(recommended - actual, 2),
                "status": "Under Cap" if actual <= recommended else "Over Cap",
            }
        )

    rule_50_30_20 = {
        "needs_target": round(income * 0.50, 2),
        "wants_target": round(income * 0.30, 2),
        "savings_target": round(income * 0.20, 2),
    }

    return {
        "user_name": savings["user_name"],
        "monthly_income": income,
        "target_savings": round(target_savings, 2),
        "fixed_unlogged_recurring": round(unlogged_fixed, 2),
        "variable_spendable_budget": round(variable_budget, 2),
        "current_variable_spending": round(actual_total, 2),
        "rule_50_30_20_targets": rule_50_30_20,
        "category_allocations": allocations,
    }
