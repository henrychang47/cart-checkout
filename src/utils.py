from datetime import date, datetime


def parse_date(value: str) -> date:
    try:
        return datetime.strptime(value.strip(), "%Y.%m.%d").date()
    except ValueError:
        raise ValueError(f"Invalid date format '{value}', expected YYYY.MM.DD")


def parse_positive_int(value: str, field_name: str) -> int:
    try:
        result = int(value)
    except ValueError:
        raise ValueError(f"{field_name} must be an integer, got '{value}'")
    if result <= 0:
        raise ValueError(f"{field_name} must be positive, got {result}")
    return result


def parse_positive_float(value: str, field_name: str) -> float:
    try:
        result = float(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a number, got '{value}'")
    if result <= 0:
        raise ValueError(f"{field_name} must be positive, got {result}")
    return result
