"""
Mock Endpoint for the University Website / Semantic Web project.

Run:
    python mock_endpoint.py

The server listens at:
    http://127.0.0.1:8000/api/chat

It uses only Python's standard library (no Flask required).
Request JSON:
    {"question": "...", "faculty": "..."}  # faculty is optional

For timeout testing, send:
    {"question": "اختبار توقف الخدمة"}
The mock server deliberately waits 8 seconds for that special test.
Set the client timeout in app.py to a shorter value (for example, 2 seconds).
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import time
from datetime import date

HOST = "127.0.0.1"
PORT = 8000
TODAY = date.today().isoformat()


def make_response(status, answer, sources=None):
    """Return the response format agreed on by the aggregation team."""
    return {
        "status": status,
        "answer": answer,
        "sources": sources or []
    }


def get_mock_answer(question, faculty=""):
    """Choose one of the four agreed response states using demo keywords."""
    q = (question or "").strip()

    if not q:
        return make_response(
            "needs_clarification",
            "من فضلك اكتب سؤالك حتى أستطيع مساعدتك."
        )

    # Special test: simulate a slow endpoint so app.py can test its timeout.
    if "اختبار توقف الخدمة" in q or "اختبار timeout" in q.lower():
        time.sleep(8)
        return make_response(
            "answered",
            "انتهى اختبار التأخير التجريبي."
        )

    # Ask the user to specify the faculty when the question needs one.
    if ("المصاريف" in q or "مصاريف" in q) and not faculty:
        return make_response(
            "needs_clarification",
            "من فضلك حدد الكلية التي تريد معرفة مصاريفها."
        )

    # ---- ردود العرض التجريبي ----
    # كل رد مكتوب عليه صراحة إنه تجريبي، ومن غير روابط مصادر وهمية.
    # الإجابات الرسمية ستأتي من فريق التجميع بعد الربط الحقيقي.
    DEMO = "[عرض تجريبي] "

    # سؤال عن العميد من غير تحديد الكلية: نطلب التوضيح
    if ("عميد" in q or "وكيل" in q) and not faculty:
        return make_response(
            "needs_clarification",
            "ما اسم الكلية التي تقصدها؟"
        )

    if "عميد" in q or "وكيل" in q:
        return make_response(
            "answered",
            DEMO + "هذا رد توضيحي لسؤالك عن " + faculty +
            ". سيحل محله الاسم الموثق مع مصدره الرسمي بعد ربط بيانات فريق التجميع."
        )

    if "الكليات" in q or "كليات" in q:
        return make_response(
            "answered",
            DEMO + "هذا رد توضيحي عن الكليات. ستظهر هنا القائمة الرسمية مع مصدرها بعد الربط الحقيقي."
        )

    if "مصاريف" in q or "المصاريف" in q:
        return make_response(
            "answered",
            DEMO + "هذا رد توضيحي عن مصاريف " + faculty +
            ". لا يُعتمد كمعلومة رسمية."
        )

    if "التقديم" in q or "موعد" in q:
        return make_response(
            "not_published",
            DEMO + "هذه المعلومة لم تُنشر رسميًا في الصفحة التي تمت مراجعتها."
        )

    return make_response(
        "not_found",
        "لم نجد في البيانات المتاحة إجابة موثقة عن سؤالك."
    )


class MockEndpointHandler(BaseHTTPRequestHandler):
    def send_json(self, status_code, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"ok": True, "service": "mock_endpoint"})
        else:
            self.send_json(404, {"error": "Route not found"})

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_json(404, {"error": "Route not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw_body = self.rfile.read(length)
            payload = json.loads(raw_body.decode("utf-8"))

            if not isinstance(payload, dict):
                self.send_json(400, {"error": "JSON body must be an object"})
                return

            question = payload.get("question", "")
            faculty = payload.get("faculty", "")

            if not isinstance(question, str) or not isinstance(faculty, str):
                self.send_json(400, {"error": "question and faculty must be strings"})
                return

            result = get_mock_answer(question, faculty)
            self.send_json(200, result)

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid JSON"})
        except Exception as exc:
            self.send_json(500, {"error": "Mock server error", "details": str(exc)})

    def log_message(self, format, *args):
        print("[Mock Endpoint]", format % args)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), MockEndpointHandler)
    print(f"Mock Endpoint is running: http://{HOST}:{PORT}/api/chat")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Mock Endpoint...")
    finally:
        server.server_close()
