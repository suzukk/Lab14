import pytest

from validators import is_valid_email, password_strength


# is_valid_email() тестүүд

@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b.co",
    ],
)
def test_valid_email(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "userexample.com",  # @ байхгүй
        "a@@b.com",         # @ нэгээс олон
        "user@domain",      # @-ийн дараа цэг байхгүй
        "@b.com",           # @-ийн өмнөх хэсэг хоосон
        "user@test.com",    # хориглосон домэйн
    ],
)
def test_invalid_email(email):
    assert is_valid_email(email) is False


# password_strength() тестүүд

@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc123", "weak"),       # 8-аас богино
        ("abcdefgh", "medium"),  # зөвхөн үсэг
        ("12345678", "medium"),  # зөвхөн тоо
        ("abc12345", "strong"),  # үсэг болон тоо
        ("a1bcdefg", "strong"),  # яг 8 тэмдэгт
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected
