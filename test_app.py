from app import is_valid_credentials


def test_valid_credentials():
    assert is_valid_credentials("sara", "Pass1234") is True


def test_short_username():
    assert is_valid_credentials("al", "Pass1234") is False


def test_short_password():
    assert is_valid_credentials("sara", "123") is False