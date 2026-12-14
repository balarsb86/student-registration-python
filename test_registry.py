import pytest

from registry import Registry


def test_register_student():
    registry = Registry()
    student = registry.register("Priya", "priya@example.com", 20)
    assert student["id"] == 1
    assert student["name"] == "Priya"
    assert registry.count() == 1


def test_ids_increase():
    registry = Registry()
    registry.register("Priya", "priya@example.com", 20)
    second = registry.register("Arun", "arun@example.com", 22)
    assert second["id"] == 2


def test_email_saved_in_lowercase():
    registry = Registry()
    student = registry.register("Priya", "Priya@Example.COM", 20)
    assert student["email"] == "priya@example.com"


def test_invalid_name_rejected():
    registry = Registry()
    with pytest.raises(ValueError, match="Invalid name"):
        registry.register("", "priya@example.com", 20)


def test_invalid_email_rejected():
    registry = Registry()
    with pytest.raises(ValueError, match="Invalid email"):
        registry.register("Priya", "not-an-email", 20)


def test_invalid_age_rejected():
    registry = Registry()
    with pytest.raises(ValueError, match="Age"):
        registry.register("Priya", "priya@example.com", 10)


def test_duplicate_email_rejected():
    registry = Registry()
    registry.register("Priya", "priya@example.com", 20)
    with pytest.raises(ValueError, match="already registered"):
        registry.register("Priya Two", "PRIYA@example.com", 21)


def test_find_by_email():
    registry = Registry()
    registry.register("Priya", "priya@example.com", 20)
    assert registry.find_by_email("priya@example.com")["name"] == "Priya"
    assert registry.find_by_email("nobody@example.com") is None


def test_remove_student():
    registry = Registry()
    registry.register("Priya", "priya@example.com", 20)
    assert registry.remove("priya@example.com") is True
    assert registry.count() == 0


def test_remove_missing_student():
    registry = Registry()
    assert registry.remove("nobody@example.com") is False


def test_average_age():
    registry = Registry()
    registry.register("Priya", "priya@example.com", 20)
    registry.register("Arun", "arun@example.com", 30)
    assert registry.average_age() == 25


def test_average_age_empty():
    assert Registry().average_age() == 0
