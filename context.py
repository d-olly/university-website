
import json
import re
from pathlib import Path

file_path = Path(__file__).parent / "data" / "faculties.json"

with open(file_path, "r", encoding="utf-8-sig") as file:
    data = json.load(file)


def _flatten_faculties(d):
    """يدعم الشكل الجديد {"universities": [{name, faculties, institutes}]}
    والشكل القديم {"faculties": [...]}، ويرجّع قائمة موحدة فيها name و university."""
    if "universities" in d:
        out = []
        for uni in d["universities"]:
            for item in uni.get("faculties", []) + uni.get("institutes", []):
                out.append({"name": item["name"], "university": uni["name"]})
        return out
    return d.get("faculties", [])


FACULTIES = _flatten_faculties(data)


def normalize_arabic(text):
    text = re.sub(r"[\u064B-\u065F\u0670]", "", text)
    text = text.replace("ـ", "")

    text = text.replace("أ", "ا")
    text = text.replace("إ", "ا")
    text = text.replace("آ", "ا")
    text = text.replace("ة", "ه")
    text = text.replace("ى", "ي")

    text = re.sub(r"\s+", " ", text).strip()

    return text


aliases = {
    "برنامج الطب والجراحة": [
        "طب", "طب بشري", "medicine"
    ],
    "برنامج العلاج الطبيعي": [
        "علاج طبيعي", "physical therapy"
    ],
    "برنامج الصيدلة": [
        "صيدلة", "pharmacy"
    ],
    "برنامج طب الفم والأسنان": [
        "أسنان", "طب أسنان", "طب الأسنان", "dentistry"
    ],
    "برنامج التمريض": [
        "تمريض", "nursing"
    ],
    "برنامج الحاسبات والذكاء الاصطناعي": [
        "حاسبات", "ذكاء اصطناعي", "AI",
        "computer science", "CS"
    ],
    "برنامج الهندسة": [
        "هندسة", "engineering"
    ],
    "برنامج الألسن": [
        "ألسن", "alsun"
    ],
    "برنامج العلوم الإدارية والمالية": [
        "علوم إدارية", "علوم مالية",
        "إدارة أعمال", "business"
    ]
}


def extract_faculty(question):
    normalized_question = normalize_arabic(question).lower()
    matches = []

    for faculty in FACULTIES:
        faculty_name = faculty["name"]

        names = [
            faculty_name,
            faculty_name.replace("برنامج ", "").replace("كلية ", "", 1)
        ]

        names.extend(aliases.get(faculty_name, []))

        for name in names:
            normalized_name = normalize_arabic(name).lower()

            pattern = r"\b(?:[وف])?(?:[بك]?(?:ال)?|لل|ل)" + re.escape(normalized_name) + r"\b"

            for match in re.finditer(pattern, normalized_question):
                matches.append(
                    (match.start(), match.end(), faculty_name)
                )

    faculties_found = set()

    for start, end, faculty_name in matches:
        if not any(
            s <= start and e >= end
            and (s < start or e > end)
            for s, e, _ in matches
        ):
            faculties_found.add(faculty_name)

    if len(faculties_found) == 1:
        return next(iter(faculties_found))

    return None



def extract_university(question):
    """يرجّع اسم الجامعة لو ذُكرت في السؤال، وإلا None."""
    normalized_question = normalize_arabic(question)

    # الأهلية أولًا، لأن "جامعة جنوب الوادي" جزء من اسمها
    options = [
        ("الأهلية", ["جامعة جنوب الوادي الأهلية", "جنوب الوادي الأهلية", "الجامعة الأهلية"]),
        ("الحكومية", ["جامعة قنا", "جامعة جنوب الوادي", "الجامعة الحكومية"]),
    ]
    for key, names in options:
        for name in names:
            if normalize_arabic(name) in normalized_question:
                for uni in data.get("universities", []):
                    if key in uni["name"] or (key == "الحكومية" and "الأهلية" not in uni["name"]):
                        return uni["name"]
                return data.get("university")
    return None


def prepare_request(question):
    faculty = extract_faculty(question)

    request_data = {
        "question": question
    }

    if faculty:
        request_data["faculty"] = faculty

    return request_data

if __name__ == "__main__":

    print(extract_faculty("فين مبنى حاسبات؟"))
    print(extract_faculty("عايز اعرف مصاريف AI"))
    print(extract_faculty("امتى امتحانات طب أسنان؟"))
    print(extract_faculty("فين كلية الهندسه؟"))
    print(extract_faculty("امتى بداية الدراسة؟"))
    print(extract_university("ايه مصاريف جامعة جنوب الوادي الأهلية؟"))
    print(extract_university("فين الجامعة الأهلية؟"))
    print(extract_university("امتى بداية الدراسة؟"))
    print(prepare_request("فين مكتبة هندسة؟"))
    print(prepare_request("مصاريف حاسبات كام؟"))
    print(prepare_request("امتى بداية الدراسة؟"))
    print(extract_faculty("ايه الفرق بين الهندسة والصيدلة؟"))
    print(extract_faculty("امتى امتحانات طب أسنان؟"))
    print(extract_faculty("مصاريف كُلِيَّة الهنــــدسة؟"))
    print(extract_faculty("عايز اعرف مصاريف ai"))
    print(extract_faculty(""))
