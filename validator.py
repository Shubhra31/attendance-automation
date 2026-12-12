
from datetime import datetime


def validate_record(record):

    # Check whether record is a dictionary
    if not isinstance(record, dict):
        return False, "Record must be a dictionary"

    # Required fields
    required_fields = [
        "employee_id",
        "employee_name",
        "date",
        "status"
    ]

    for field in required_fields:

        if field not in record:
            return False, f"Missing field: {field}"

        if not isinstance(record[field], str) or not record[field].strip():
            return False, f"Invalid or empty field: {field}"

    # Validate employee ID
    if not record["employee_id"].startswith("EMP"):
        return False, "Invalid employee ID"

    # Validate date
    try:
        datetime.strptime(record["date"], "%Y-%m-%d")
    except ValueError:
        return False, "Invalid date format"

    # Validate attendance status
    if record["status"].capitalize() not in ["Present", "Absent"]:
        return False, "Invalid attendance status"

    return True, "Valid record"
