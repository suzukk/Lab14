#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1: яг ижил мөр, U2: өөр хүнд давхар олгосон staff_id."""
    found = []
    seen_rows = set()
    seen_ids = {}

    for n, r in rows:
        # U1: бүх талбараараа ижил мөр
        key = tuple(r.values())
        if key in seen_rows:
            found.append((n, "U1 яг ижил мөр"))
        seen_rows.add(key)

        # U2: ижил ID өөр овог/нэртэй хүнд олгогдсон эсэх
        staff_id = r["staff_id"].strip()
        person = (r["lastname"].strip(), r["firstname"].strip())

        if staff_id:
            if staff_id in seen_ids and seen_ids[staff_id] != person:
                found.append((n, "U2 staff_id өөр хүнд давхар олгогдсон"))
            else:
                seen_ids[staff_id] = person

    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    """C1: заавал байх талбар хоосон эсвэл орлуулагч утгатай."""
    found = []

    required = [
        "staff_id", "lastname", "firstname", "unit_id", "unit_name",
        "job_title", "education", "email", "hire_date", "updated_at"
    ]

    missing_values = {
        "", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгүи",
        "мэдээлэл байхгvй"
    }

    for n, r in rows:
        for field in required:
            value = r[field].strip()

            if value.lower() in missing_values:
                found.append((n, f"C1 {field} дутуу"))

    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    """V1-V5: email, огноо, утас, өрөөний форматыг шалгана."""
    found = []

    def missing(value):
        return value.strip().lower() in {
            "", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгүи",
            "мэдээлэл байхгvй"
        }

    def valid_date(value):
        try:
            return date.fromisoformat(value).isoformat() == value
        except ValueError:
            return False

    for n, r in rows:
        email = r["email"].strip()

        # V1: нэг зөв email хаяг
        if not missing(email):
            if not re.fullmatch(
                r"[^@\s,;]+@[^@\s,;]+\.[^@\s,;]+", email
            ):
                found.append((n, "V1 email формат буруу"))

        # V2: hire_date огнооны формат
        hire = r["hire_date"].strip()
        if not missing(hire):
            if not valid_date(hire):
                found.append((n, "V2 hire_date формат буруу"))
            elif date.fromisoformat(hire) > AS_OF:
                found.append((n, "V2 hire_date ирээдүйн огноо"))

        # V3: updated_at огнооны формат
        updated = r["updated_at"].strip()
        if not missing(updated) and not valid_date(updated):
            found.append((n, "V3 updated_at формат буруу"))

        # V4: утасны дугаар
        phone = r["ext_phone"].strip()
        if not missing(phone) and not re.fullmatch(r"\d{4}", phone):
            found.append((n, "V4 ext_phone формат буруу"))

        # V5: өрөөний дугаар
        room = r["room"].strip()
        if not missing(room) and not re.fullmatch(r"\d{3}[а-яё]?", room):
            found.append((n, "V5 room формат буруу"))

    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    """S1-S3: нэр, албан тушаал, боловсролын утгын нийцлийг шалгана."""
    found = []

    def valid_name(value):
        # Кирилл үсэг болон зураасыг зөвшөөрнө.
        # Монголын Ө, Ү үсгийг мөн зөвшөөрнө.
        value = value.strip()

        if not value:
            return False

        for char in value:
            if char == "-":
                continue
            if not char.isalpha() or "CYRILLIC" not in __import__("unicodedata").name(char, ""):
                return False

        return True

    valid_jobs = {
        "Профессор", "Дэд профессор", "Ахлах багш", "Багш",
        "Туслах багш", "Мэргэжилтэн", "Ахлах мэргэжилтэн",
        "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"
    }

    valid_education = {"Бакалавр", "Магистр", "Доктор"}

    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]

            if value != value.strip() or not valid_name(value):
                found.append((n, f"S1 {field} формат нийцэхгүй"))

        if r["job_title"].strip() not in valid_jobs:
            found.append((n, "S2 job_title жагсаалтад байхгүй"))

        if r["education"].strip() not in valid_education:
            found.append((n, "S3 education жагсаалтад байхгүй"))

    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    """A1-A2: нэгжийн ID болон нэрийг units.csv лавлахтай тулгана."""
    found = []

    for n, r in rows:
        unit_id = r["unit_id"].strip()
        unit_name = r["unit_name"].strip()

        # A1: unit_id лавлахад байгаа эсэх
        if unit_id and unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))

        # A2: unit_name нь unit_id-тэй тохирч байгаа эсэх
        elif unit_id in units and unit_name != units[unit_id]:
            found.append((n, "A2 unit_name лавлахтай тохирохгүй"))

    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    """T1: updated_at нь 2 жилээс илүү хугацаагаар хуучирсан эсэх."""
    found = []
    threshold = date(AS_OF.year - 2, AS_OF.month, AS_OF.day)

    missing_values = {
        "", "-", "0", "мэдээлэл байхгүй",
        "мэдээлэл байхгүи", "мэдээлэл байхгvй"
    }

    for n, r in rows:
        value = r["updated_at"].strip()

        if value.lower() in missing_values:
            continue

        try:
            updated = date.fromisoformat(value)
        except ValueError:
            continue

        if updated < threshold:
            found.append((n, "T1 updated_at 2 жилээс хуучирсан"))

    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагчийн хослол ганц мөрт таарч буй мөрүүдийг олно."""
    counts = Counter()
    keys = {}

    for n, r in rows:
        key = tuple(r[field].strip() for field in qi)
        keys[n] = key
        counts[key] += 1

    return [
        n for n, key in keys.items()
        if counts[key] == 1
    ]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
