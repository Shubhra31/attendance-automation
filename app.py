
import json
import csv
import io
import streamlit as st

from pathlib import Path
from validator import validate_record
from processor import aggregate_weekly
from mock_service import send_report

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "attendance.json"

st.set_page_config(
    page_title="Attendance Digest",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Automations - Attendance Digest")
st.write("Weekly employee attendance automation dashboard")

st.info("Upload-free demo using sample attendance records.")

if st.button("Generate Weekly Attendance Report"):

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    valid_records = []
    seen = set()
    rejected = 0

    for record in records:
        is_valid, message = validate_record(record)

        if not is_valid:
            rejected += 1
            continue

        key = (record["employee_id"], record["date"])

        if key in seen:
            rejected += 1
            continue

        seen.add(key)
        valid_records.append(record)

    report = aggregate_weekly(valid_records)

    st.session_state["report"] = report
    st.session_state["rejected"] = rejected

if "report" in st.session_state:

    report = st.session_state["report"]

    st.subheader("Weekly Attendance Report")

    col1, col2, col3 = st.columns(3)

    col1.metric("Valid Records", sum(x["total"] for x in report))
    col2.metric("Rejected Records", st.session_state["rejected"])
    col3.metric("Employees", len(report))

    st.dataframe(report, use_container_width=True)

    csv_buffer = io.StringIO()
    writer = csv.DictWriter(
        csv_buffer,
        fieldnames=list(report[0].keys())
    )
    writer.writeheader()
    writer.writerows(report)

    st.download_button(
        "Download CSV Report",
        data=csv_buffer.getvalue(),
        file_name="weekly_report.csv",
        mime="text/csv"
    )

    st.divider()
    st.subheader("Human Approval")

    approved = st.checkbox("I approve this attendance report")

    if st.button("Send Report to Mock Service", disabled=not approved):

        success = send_report(report, max_retries=3)

        if success:
            st.success("Report delivered successfully!")
        else:
            st.error("Report delivery failed after all retries.")
