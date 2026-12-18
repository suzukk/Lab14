"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрмийн тестүүд.
Ажиллуулах: pytest -v
"""
from check_staff import (
    check_uniqueness,
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def row(**kw):
    """Бүх дүрмийг хангасан цэвэр мөр."""
    base = {
        "staff_id": "S10001",
        "lastname": "Бат",
        "firstname": "Болд",
        "unit_id": "U01",
        "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш",
        "education": "Магистр",
        "email": "bold.b@example.edu",
        "ext_phone": "1234",
        "room": "304",
        "hire_date": "2015-09-01",
        "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


# -------------------- Uniqueness --------------------

def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Сүх",
            email="sukh.b@example.edu")
    )
    assert check_uniqueness(rows) == []


def test_u2_same_id_different_person_is_found():
    rows = rows_of(
        row(),
        row(lastname="Дорж", firstname="Сүх")
    )
    result = check_uniqueness(rows)
    assert any(n == 3 and "U2" in reason for n, reason in result)


def test_u2_same_id_same_person_is_not_conflict():
    rows = rows_of(
        row(),
        row(email="another@example.edu")
    )
    result = check_uniqueness(rows)
    assert not any("U2" in reason for _, reason in result)


# -------------------- Completeness --------------------

def test_c1_missing_required_email_is_found():
    rows = rows_of(row(email=""))
    result = check_completeness(rows)
    assert any(n == 2 and "email" in reason for n, reason in result)


def test_c1_optional_room_can_be_empty():
    rows = rows_of(row(room=""))
    assert check_completeness(rows) == []


# -------------------- Validity --------------------

def test_v1_invalid_email_is_found():
    rows = rows_of(row(email="not-an-email"))
    result = check_validity(rows)
    assert any(n == 2 and "V1" in reason for n, reason in result)


def test_valid_email_and_dates_are_accepted():
    rows = rows_of(row())
    assert check_validity(rows) == []


# -------------------- Consistency --------------------

def test_s1_latin_character_in_name_is_found():
    rows = rows_of(row(firstname="Bолд"))
    result = check_consistency(rows)
    assert any(n == 2 and "S1" in reason for n, reason in result)


def test_s1_and_s3_clean_values_are_accepted():
    rows = rows_of(row())
    assert check_consistency(rows) == []


# -------------------- Accuracy --------------------

def test_a2_wrong_unit_name_is_found():
    rows = rows_of(row(unit_name="Хүний нөөцийн алба"))
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    result = check_accuracy(rows, units)
    assert any(n == 2 and "A2" in reason for n, reason in result)


def test_a1_unknown_unit_id_is_found():
    rows = rows_of(row(unit_id="U99"))
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    result = check_accuracy(rows, units)
    assert any(n == 2 and "A1" in reason for n, reason in result)


# -------------------- Timeliness --------------------

def test_t1_old_updated_at_is_found():
    rows = rows_of(row(updated_at="2024-08-31"))
    result = check_timeliness(rows)
    assert any(n == 2 and "T1" in reason for n, reason in result)


def test_t1_recent_updated_at_is_accepted():
    rows = rows_of(row(updated_at="2026-03-01"))
    assert check_timeliness(rows) == []


# -------------------- k-anonymity --------------------

def test_k_anonymity_finds_singleton_combination():
    rows = rows_of(
        row(),
        row(staff_id="S10002"),
        row(staff_id="S10003", unit_id="U02")
    )
    assert k_anonymity(rows) == [4]


def test_k_anonymity_does_not_flag_repeated_combination():
    rows = rows_of(
        row(),
        row(staff_id="S10002"),
        row(staff_id="S10003")
    )
    assert k_anonymity(rows) == []
