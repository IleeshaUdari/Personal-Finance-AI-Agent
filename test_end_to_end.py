from fastapi.testclient import TestClient

from api import app
from finance_store import (
    compute_affordability,
    compute_budget_plan,
    compute_category_expenses,
    compute_savings_metrics,
    compute_spending_analysis,
    get_user_transactions,
    list_users,
    reset_to_defaults,
)
from persoanl_finance_agent import ask_detailed


def test_deterministic_engine():
    reset_to_defaults()
    users = list_users()
    assert len(users) == 8

    for uid in users:
        s = compute_savings_metrics(uid)
        assert s["monthly_income"] > 0
        assert (
            abs(
                (s["monthly_income"] - s["committed_total_expenses"])
                - s["net_savings_after_all_commitments"]
            )
            < 1e-6
        )
        cat = compute_category_expenses(uid)
        assert len(cat["categories"]) > 0
        analysis = compute_spending_analysis(uid)
        assert 0 <= analysis["financial_health_score"] <= 100
        budget = compute_budget_plan(uid)
        assert len(budget["category_allocations"]) > 0

    aff_stretch = compute_affordability("1", "Phone", 25000, 1)
    assert aff_stretch["verdict"] == "Stretch (Impacts Savings Goal)"

    aff_comfort = compute_affordability("1", "Phone", 25000, 3)
    assert aff_comfort["verdict"] == "Comfortable"
    print("[PASS] Deterministic finance engine verified across all 8 users.")


def test_fastapi_endpoints():
    reset_to_defaults()
    client = TestClient(app)

    assert client.get("/health").status_code == 200
    assert len(client.get("/users").json()["users"]) == 8

    dash = client.get("/users/1/dashboard")
    assert dash.status_code == 200
    assert dash.json()["profile"]["name"] == "Amal"

    add_tx = client.post(
        "/users/1/transactions",
        json={"description": "Test Tea", "category": "Food", "amount": 500},
    )
    assert add_tx.status_code == 200
    txs = get_user_transactions("1")
    assert txs[-1]["description"] == "Test Tea"

    del_tx = client.delete(f"/users/1/transactions/{len(txs) - 1}")
    assert del_tx.status_code == 200

    aff = client.post(
        "/users/1/affordability",
        json={"item_name": "Monitor", "item_cost": 30000, "payment_months": 3},
    )
    assert aff.status_code == 200
    assert aff.json()["verdict"] == "Comfortable"

    assert client.post("/reset").status_code == 200
    print("[PASS] FastAPI REST endpoints verified.")


def test_live_langchain_agent():
    reset_to_defaults()

    # 1. Category + Budget
    r1 = ask_detailed(
        "How much did I spend on Food and create a monthly budget for me?",
        "1",
        "e2e-test-1",
    )
    tools1 = [t["tool_name"] for t in r1["tool_trace"]]
    assert "get_category_expenses" in tools1 or "analyze_spending" in tools1
    assert "create_budget" in tools1
    print("[PASS] Agent Test 1 tools:", tools1)

    # 2. Natural-language expense logging
    before_count = len(get_user_transactions("1"))
    r2 = ask_detailed(
        "Add a new expense of 2500 LKR for Coffee under Food and tell me my updated savings.",
        "1",
        "e2e-test-2",
    )
    tools2 = [t["tool_name"] for t in r2["tool_trace"]]
    assert "add_transaction_tool" in tools2
    after_count = len(get_user_transactions("1"))
    assert after_count == before_count + 1
    print("[PASS] Agent Test 2 logged transaction! Tools:", tools2)

    reset_to_defaults()
    print("[PASS] Reset demo data cleanly after tests.")


if __name__ == "__main__":
    test_deterministic_engine()
    test_fastapi_endpoints()
    test_live_langchain_agent()
    print("ALL END-TO-END CHECKS PASSED!")
