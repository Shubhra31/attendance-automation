
from datetime import datetime, timedelta
from collections import defaultdict


def aggregate_weekly(records):

    weekly_data = defaultdict(lambda: {
        "employee_name": "",
        "present": 0,
        "absent": 0,
        "total": 0
    })

    for record in records:

        date = datetime.strptime(
            record["date"], "%Y-%m-%d"
        ).date()

        week_key = (
            date.isocalendar().year,
            date.isocalendar().week,
            record["employee_id"]
        )

        weekly_data[week_key]["employee_name"] = record["employee_name"]
        weekly_data[week_key]["total"] += 1

        if record["status"].capitalize() == "Present":
            weekly_data[week_key]["present"] += 1
        else:
            weekly_data[week_key]["absent"] += 1

    results = []

    for key, value in weekly_data.items():

        year, week, employee_id = key

        attendance_percentage = (
            value["present"] / value["total"]
        ) * 100

        week_start = datetime.fromisocalendar(
            year, week, 1
        ).date()

        week_end = week_start + timedelta(days=6)

        results.append({
            "employee_id": employee_id,
            "employee_name": value["employee_name"],
            "week": f"{year}-W{week:02d}",
            "week_start": str(week_start),
            "week_end": str(week_end),
            "present": value["present"],
            "absent": value["absent"],
            "total": value["total"],
            "attendance_percentage": round(
                attendance_percentage, 2
            )
        })

    return results
