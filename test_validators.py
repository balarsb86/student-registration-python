from validators import validate_name, validate_email, validate_age


def test_valid_name():
    assert validate_name("Priya Sharma") is True


def test_name_too_short():
    assert validate_name("A") is False


def test_name_with_digits():
    assert validate_name("Priya123") is False


def test_name_not_a_string():
    assert validate_name(None) is False


def test_valid_email():
    assert validate_email("priya@example.com") is True


def test_email_without_at():
    assert validate_email("priya.example.com") is False


def test_email_without_dot_in_domain():
    assert validate_email("priya@example") is False


def test_email_with_space():
    assert validate_email("pri ya@example.com") is False


def test_email_empty_local_part():
    assert validate_email("@example.com") is False


def test_email_domain_ends_with_dot():
    assert validate_email("priya@example.") is False


def test_email_not_a_string():
    assert validate_email(123) is False


def test_valid_age():
    assert validate_age(20) is True


def test_age_limits():
    assert validate_age(16) is True
    assert validate_age(60) is True
    assert validate_age(15) is False
    assert validate_age(61) is False


def test_age_not_a_number():
    assert validate_age("20") is False
