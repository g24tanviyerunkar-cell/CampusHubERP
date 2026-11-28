from app.utils.error_handler import handle_errors


@handle_errors
def divide(a, b):
    return a / b


def test_valid_division():
    assert divide(10, 2) == 5


def test_zero_division():
    assert divide(10, 0) is None