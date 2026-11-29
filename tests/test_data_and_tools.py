"""Tools and data: fast tests, no model and no keys needed."""
import json

from dukkan.config import DATA_DIR
from dukkan.db import find_order, find_policy, normalise_order_id, save_ticket


def test_known_orders_used_in_lab_guides():
    for oid, status in [("DK-10482", "out_for_delivery"), ("DK-10517", "delayed"),
                        ("DK-10533", "delivered"), ("DK-10490", "delivered")]:
        assert find_order(oid)["status"] == status


def test_order_view_has_no_personal_data():
    order = find_order("DK-10482")
    for field in ("name", "phone", "email", "address"):
        assert field not in order


def test_order_id_normalisation():
    assert normalise_order_id("dk10482") == "DK-10482"
    assert normalise_order_id(" DK 10482 ") == "DK-10482"
    assert find_order("dk 10482")["order_id"] == "DK-10482"


def test_letter_o_is_not_fixed_silently():
    assert find_order("DK-1O482") is None


def test_policies_exist_in_both_languages():
    for topic in ("returns", "shipping", "warranty"):
        assert "14 days" in find_policy("returns")["text"]
        assert find_policy(topic, "ar")["language"] == "ar"
    assert "error" in find_policy("refunds")


def test_ticket_is_written(ticket_dir):
    t = save_ticket("Customer charged twice", "HIGH", "dk10533")
    assert t["priority"] == "high" and t["order_id"] == "DK-10533"
    assert len(list(ticket_dir.glob("T-*.json"))) == 1


def test_message_bank():
    rows = [json.loads(x) for x in (DATA_DIR / "messages.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 60
    assert {r["language"] for r in rows} == {"english", "arabic", "egyptian", "franco", "mixed"}
    test_ids = {json.loads(x)["id"] for x in (DATA_DIR / "lab1b_test.jsonl").read_text(encoding="utf-8").splitlines()}
    assert len(test_ids) == 12
