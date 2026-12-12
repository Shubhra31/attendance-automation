
import json
import csv
import logging
import argparse

from pathlib import Path

from validator import validate_record
from processor import aggregate_weekly
from mock_service import send_report


BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "attendance.json"
OUTPUT_FILE = BASE_DIR / "output" / "weekly_report.csv"
LOG_FILE = BASE_DIR / "logs" / "automation.log"


logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def load_attendance():
    logging.info("Loading attendance records")

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("Attendance data must be a JSON list")

    return records


def validate_attendance(records):
    valid_records = []
    seen_records = set()

    for record in records:
        is_valid, message = validate_record(record)

        if not is_valid:
            logging.warning(f"Rejected record: {message} | {record}")
            print("Rejected:", message)
            continue

        unique_key = (
            record["employee_id"],
            record["date"]
        )

        if unique_key in seen_records:
            logging.warning(f"Duplicate record rejected: {unique_key}")
            print("Rejected duplicate:", unique_key)
            continue

        seen_records.add(unique_key)
        valid_records.append(record)

        logging.info(f"Accepted record: {record['employee_id']}")

    return valid_records


def save_report(report):
    if not report:
        logging.warning("No valid attendance data to export")
        print("No report generated.")
        return False

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = list(report[0].keys())

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(report)

    logging.info("Weekly attendance report saved")

    print("\nWeekly report saved at:")
    print(OUTPUT_FILE)

    return True


def display_report(report):
    print("\n========== WEEKLY ATTENDANCE DIGEST ==========")

    for item in report:
        print("\nEmployee:", item["employee_name"])
        print("Employee ID:", item["employee_id"])
        print("Week:", item["week"])
        print("Present:", item["present"])
        print("Absent:", item["absent"])
        print("Attendance:", item["attendance_percentage"], "%")

    print("\n==============================================")


def run_automation(simulate_failure=False, simulate_total_failure=False):
    logging.info("Attendance automation started")

    try:
        records = load_attendance()

        print("Total input records:", len(records))

        valid_records = validate_attendance(records)

        print("\nValid records:", len(valid_records))
        print("Rejected records:", len(records) - len(valid_records))

        if not valid_records:
            logging.warning("No valid records found")
            return

        weekly_report = aggregate_weekly(valid_records)

        display_report(weekly_report)

        saved = save_report(weekly_report)

        if not saved:
            return

        print("\nHuman approval required before mock delivery.")

        approval = input("Do you approve this report? (yes/no): ").strip().lower()

        if approval not in ["yes", "y"]:
            logging.info("Human approval denied")
            print("Report delivery cancelled.")
            return

        logging.info("Human approval received")

        if simulate_total_failure:
            fail_attempts = 3
        elif simulate_failure:
            fail_attempts = 2
        else:
            fail_attempts = 0

        success = send_report(
            weekly_report,
            fail_attempts=fail_attempts,
            max_retries=3
        )

        if success:
            logging.info("Attendance automation completed successfully")
            print("\nAutomation completed successfully!")
        else:
            logging.error("Mock service failed after all retries")
            print("\nAutomation finished with service failure.")

    except FileNotFoundError:
        logging.exception("Attendance input file not found")
        print("Error: attendance.json file not found.")

    except json.JSONDecodeError:
        logging.exception("Invalid JSON input")
        print("Error: Invalid JSON format.")

    except Exception:
        logging.exception("Unexpected automation error")
        print("An unexpected error occurred. Check automation.log.")

    finally:
        logging.info("Attendance automation execution ended")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Weekly Attendance Automation"
    )

    parser.add_argument("--simulate-failure", action="store_true")
    parser.add_argument("--simulate-total-failure", action="store_true")

    args = parser.parse_args()

    run_automation(
        simulate_failure=args.simulate_failure,
        simulate_total_failure=args.simulate_total_failure
    )
