import os
import time

import requests
from flask import Flask, request, jsonify, render_template, session

from context import prepare_request, extract_faculty, normalize_arabic as normalize_ar
from mock_endpoint import get_mock_answer

app = Flask(__name__)
# على الاستضافة: اضبطي SECRET_KEY كمتغير بيئة (أي نص طويل عشوائي)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")

# رابط الـ Router (فريق التجميع) كاملًا مع المسار، مثال: https://xxxx.up.railway.app/route
# لو فاضي: الموقع يستخدم الـ mock الداخلي (ردود تجريبية) ولا يحتاج أي سيرفر آخر.
ROUTER_URL = os.environ.get("ROUTER_URL", "").strip()
FACULTY_MEMORY_SECONDS = 600  # الكلية المحفوظة تُنسى بعد 10 دقايق من آخر استخدام
REQUEST_TIMEOUT = (5, 30)  # 5 ثواني للاتصال، و30 للرد (أول سؤال عندهم قد يتأخر)

# الصفحة ترسل gov أو nat، والـ Router ينتظر Public أو National
UNIVERSITY_MAP = {"gov": "Public", "nat": "National",
                  "Public": "Public", "National": "National"}


def error_reply(message, endpoint, code):
    return jsonify({"answer": message, "sources": [], "endpoint": endpoint}), code


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({"ok": True, "mode": "router" if ROUTER_URL else "mock"})


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_question = (data.get("query") or "").strip()[:500]

    if not user_question:
        return error_reply("من فضلك اكتب سؤالك أولًا.", "error", 400)

    detected_faculty = extract_faculty(user_question)

    # لو المستخدم بدّل الجامعة (حكومي/أهلي) ننسى الكلية المحفوظة
    current_uni = data.get("university")
    if session.get("university") != current_uni:
        session.pop("faculty", None)
        session.pop("pending_question", None)
        session["university"] = current_uni

    # الكلية المحفوظة تنتهي صلاحيتها بعد فترة
    if time.time() - session.get("faculty_ts", 0) > FACULTY_MEMORY_SECONDS:
        session.pop("faculty", None)

    # رد المستخدم على طلب التوضيح: نعيد السؤال الأصلي مع الكلية
    if session.get("pending_question") and detected_faculty:
        question = session.pop("pending_question")
        faculty = detected_faculty
    else:
        question = user_question
        # سؤال عن «الجامعة» نفسها (مثل رئيس الجامعة): لا نلصق به كلية قديمة من رسالة سابقة
        about_university = "الجامعة" in normalize_ar(user_question) or "الجامعه" in normalize_ar(user_question)
        faculty = detected_faculty or (None if about_university else session.get("faculty"))

    if faculty:
        session["faculty"] = faculty
        session["faculty_ts"] = time.time()

    payload = prepare_request(question)
    if faculty:
        payload["faculty"] = faculty
    university = UNIVERSITY_MAP.get(data.get("university"))
    if university:
        payload["university"] = university

    try:
        if ROUTER_URL:
            response = requests.post(ROUTER_URL, json=payload, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            result = response.json()
        else:
            if "اختبار توقف الخدمة" in question:   # محاكاة تأخر الخدمة بدون تعطيل السيرفر
                return error_reply("الخدمة استغرقت وقتًا طويلًا. حاول مرة أخرى.", "timeout", 504)
            result = get_mock_answer(question, payload.get("faculty", ""))

        status = result.get("status", "")
        if status == "success":      # الراوتر الحالي يرجّع success بدل answered
            status = "answered"
        if status == "needs_clarification":
            session["pending_question"] = question

        sources = result.get("sources", [])
        source_urls = [s.get("url", "") if isinstance(s, dict) else s for s in sources]

        return jsonify({
            "answer": result.get("answer", "لم أتمكن من الحصول على إجابة."),
            "sources": source_urls,
            "endpoint": "router" if ROUTER_URL else "mock_endpoint",
            "status": status,
            "faculty": faculty,   # الكلية المستخدمة في الإجابة، لتظهر للمستخدم
        })

    except requests.exceptions.Timeout:
        return error_reply("الخدمة استغرقت وقتًا طويلًا. حاول مرة أخرى.", "timeout", 504)
    except requests.exceptions.ConnectionError:
        return error_reply("تعذر الاتصال بالخدمة حاليًا. حاول لاحقًا.", "offline", 503)
    except (requests.exceptions.RequestException, ValueError):
        return error_reply("حدث خطأ أثناء الاتصال بالخدمة.", "error", 500)


@app.route("/api/reset", methods=["POST"])
def reset():
    """ينسى الكلية والسؤال المعلّق (زر × في الشات)."""
    for key in ("faculty", "faculty_ts", "pending_question"):
        session.pop(key, None)
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1",
            port=int(os.environ.get("PORT", 5000)))
