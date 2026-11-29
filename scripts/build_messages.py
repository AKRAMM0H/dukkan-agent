"""Write the synthetic customer messages used across the labs.

Run from the repo root:  python scripts/build_messages.py
Each message is labelled with intent, language style, order ID and urgency.
Labels: intent in {order_status, return_request, delivery_delay, complaint, other};
language in {english, arabic, egyptian, franco, mixed}; urgency in {low, normal, high}.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

M = [
    # id, text, intent, language, order_id, urgency
    ("M01", "Hi, my order DK-10482 still hasn't arrived. It's been six days.", "delivery_delay", "english", "DK-10482", "high"),
    ("M02", "Where is my order DK-10517?", "order_status", "english", "DK-10517", "normal"),
    ("M03", "I want to return the jacket from order DK-10490, it doesn't fit.", "return_request", "english", "DK-10490", "normal"),
    ("M04", "The courier was rude and threw the box at my door. Order DK-10533.", "complaint", "english", "DK-10533", "high"),
    ("M05", "Do you deliver to Aswan?", "other", "english", None, "low"),
    ("M06", "Can I change the size of my shoes? Order number DK 10482", "return_request", "english", "DK-10482", "normal"),
    ("M07", "I was charged twice for DK-10533, please fix this today.", "complaint", "english", "DK-10533", "high"),
    ("M08", "When will dk10517 be delivered? It was supposed to come last week.", "delivery_delay", "english", "DK-10517", "high"),
    ("M09", "What's your warranty on earbuds?", "other", "english", None, "low"),
    ("M10", "Order DK-10455 status please", "order_status", "english", "DK-10455", "normal"),
    ("M11", "My air fryer arrived broken. I need a replacement.", "return_request", "english", None, "high"),
    ("M12", "Is cash on delivery available in Tanta?", "other", "english", None, "low"),

    ("M13", "أريد إرجاع الحذاء الذي اشتريته الأسبوع الماضي، المقاس غير مناسب.", "return_request", "arabic", None, "normal"),
    ("M14", "ما هي حالة الطلب رقم DK-10482؟", "order_status", "arabic", "DK-10482", "normal"),
    ("M15", "لم يصل طلبي DK-10517 حتى الآن رغم مرور الموعد المحدد.", "delivery_delay", "arabic", "DK-10517", "high"),
    ("M16", "هل الشحن مجاني إلى الإسكندرية؟", "other", "arabic", None, "low"),
    ("M17", "وصلني المنتج تالفًا في الطلب DK-10533 وأطلب استبداله.", "return_request", "arabic", "DK-10533", "high"),
    ("M18", "أشكو من سوء معاملة مندوب التوصيل.", "complaint", "arabic", None, "high"),
    ("M19", "كم مدة ضمان الموبايل؟", "other", "arabic", None, "low"),
    ("M20", "متى يصل الطلب DK-10467؟", "order_status", "arabic", "DK-10467", "normal"),
    ("M21", "تم خصم المبلغ مرتين من بطاقتي، أرجو الحل بسرعة.", "complaint", "arabic", None, "high"),
    ("M22", "هل يمكنني تغيير عنوان التوصيل للطلب DK-10482؟", "other", "arabic", "DK-10482", "normal"),
    ("M23", "أريد استرداد المبلغ للطلب DK-10490.", "return_request", "arabic", "DK-10490", "normal"),
    ("M24", "شكرًا على سرعة التوصيل.", "other", "arabic", None, "low"),

    ("M25", "الأوردر بتاعي اتأخر جدًا، هو فين يا جماعة؟", "delivery_delay", "egyptian", None, "high"),
    ("M26", "الأوردر DK-10482 فين؟", "order_status", "egyptian", "DK-10482", "normal"),
    ("M27", "عايز أرجّع الجزمة، المقاس طلع صغير", "return_request", "egyptian", None, "normal"),
    ("M28", "المندوب كلمني بقلة ذوق وما رضيش يستنى", "complaint", "egyptian", None, "high"),
    ("M29", "الشحن لإسكندرية بكام؟", "other", "egyptian", None, "low"),
    ("M30", "طلبت مقاس غلط في DK-10490 وعايز أبدله", "return_request", "egyptian", "DK-10490", "normal"),
    ("M31", "الأوردر DK-10517 اتأخر أسبوع ومحدش بيرد", "delivery_delay", "egyptian", "DK-10517", "high"),
    ("M32", "القلاية وصلت مكسورة!! عايز حل النهارده", "return_request", "egyptian", None, "high"),
    ("M33", "الضمان على الموبايل كام شهر؟", "other", "egyptian", None, "low"),
    ("M34", "اتخصم مني الفلوس مرتين في DK-10533", "complaint", "egyptian", "DK-10533", "high"),
    ("M35", "ينفع أدفع كاش عند الاستلام في طنطا؟", "other", "egyptian", None, "low"),
    ("M36", "الأوردر رقم DK-10461 وصل ولا لسه؟", "order_status", "egyptian", "DK-10461", "normal"),

    ("M37", "3ayez a3raf el order rakam DK-10517 hywsal emta?", "order_status", "franco", "DK-10517", "normal"),
    ("M38", "3ayez arga3 el shoes, el size msh mazboot", "return_request", "franco", None, "normal"),
    ("M39", "el order bta3y et2a5ar gedan, DK-10482", "delivery_delay", "franco", "DK-10482", "high"),
    ("M40", "el mandoob kan wa7esh awy w msh mo7taram", "complaint", "franco", None, "high"),
    ("M41", "el shipping le eskendereya b kam?", "other", "franco", None, "low"),
    ("M42", "3ayez arga3 7aga kant sale", "return_request", "franco", None, "normal"),
    ("M43", "fein el order DK 10533?", "order_status", "franco", "DK-10533", "normal"),
    ("M44", "et5asam meny marteen ya gama3a 3ala DK-10533!!", "complaint", "franco", "DK-10533", "high"),
    ("M45", "el damaan 3al mobile kam shahr?", "other", "franco", None, "low"),
    ("M46", "el air fryer wesel maksoor, 3ayez badal", "return_request", "franco", None, "high"),
    ("M47", "3ayez a3raf el order DK 1O482 fein", "order_status", "franco", "DK-1O482", "normal"),
    ("M48", "momken a3'ayar el address?", "other", "franco", None, "low"),

    ("M49", "Hi, الأوردر DK-10482 لسه ما وصلش", "delivery_delay", "mixed", "DK-10482", "high"),
    ("M50", "I want to return el gazma please", "return_request", "mixed", None, "normal"),
    ("M51", "Order DK-10517 فين؟ it's very late", "delivery_delay", "mixed", "DK-10517", "high"),
    ("M52", "the delivery guy was very rude, مش مقبول", "complaint", "mixed", None, "high"),
    ("M53", "Is shipping free لو الطلب فوق 500؟", "other", "mixed", None, "low"),
    ("M54", "Please check order DK-10455, عايز أعرف الحالة", "order_status", "mixed", "DK-10455", "normal"),
    ("M55", "refund el DK-10490 please, el jacket msh 3agbny", "return_request", "mixed", "DK-10490", "normal"),
    ("M56", "charged twice on my card يا جماعة", "complaint", "mixed", None, "high"),
    ("M57", "warranty bta3 el earbuds kam?", "other", "mixed", None, "low"),
    ("M58", "where is DK-10467 بالظبط؟", "order_status", "mixed", "DK-10467", "normal"),
    ("M59", "the kettle stopped working بعد أسبوع", "return_request", "mixed", None, "normal"),
    ("M60", "thanks, وصل الأوردر سليم", "other", "mixed", None, "low"),
]

# Lab 1b: 12 test messages (never reuse these as few-shot examples).
LAB1B_TEST = ["M01", "M08", "M14", "M17", "M26", "M31", "M34", "M37", "M43", "M39", "M51", "M55"]
LAB1A = ["M01", "M13", "M25", "M37"]


def main():
    rows = [dict(id=i, text=t, intent=it, language=lg, order_id=oid, urgency=u) for i, t, it, lg, oid, u in M]
    assert len(rows) == 60 and len({r["id"] for r in rows}) == 60
    by_id = {r["id"]: r for r in rows}
    with open(ROOT / "data" / "messages.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(ROOT / "data" / "lab1b_test.jsonl", "w", encoding="utf-8") as f:
        for i in LAB1B_TEST:
            f.write(json.dumps(by_id[i], ensure_ascii=False) + "\n")
    with open(ROOT / "data" / "lab1a_messages.txt", "w", encoding="utf-8") as f:
        for i in LAB1A:
            f.write(by_id[i]["text"] + "\n")
    print("Wrote data/messages.jsonl (60), data/lab1b_test.jsonl (12), data/lab1a_messages.txt (4)")


if __name__ == "__main__":
    main()
