AI-Powered Attendance Automation System

About the Project

This project automates the process of preparing weekly employee attendance reports using Python.
It takes attendance details from a JSON file, checks whether the records are valid, removes duplicate entries and calculates each employee's weekly attendance percentage. The final report is saved as a CSV file.
I also added a human approval step before sending the report to a mock service. If the service fails, the system automatically retries up to three times.

What This Project Does

Reads employee attendance from a JSON file.
Checks records for missing or invalid details.
Identifies duplicate attendance entries.
Calculates weekly present and absent days.
Generates attendance percentages.
Saves the report in CSV format.
Asks for approval before mock delivery.
Retries automatically if delivery fails.
Maintains logs of the automation process.

Tools and Technologies

Python
JSON and CSV
Python Logging
Python Standard Library
How to Run

Create a virtual environment:

python -m venv .venv

Activate it on Windows:
.venv\Scripts\activate

Run the project:
python main.py

To test retry handling:
python main.py --simulate-failure

To test complete service failure:
python main.py --simulate-total-failure

Testing

I tested the project in three scenarios:

Normal execution – The attendance report was generated and delivered successfully.

Temporary failure – The service failed twice but accepted the report on the third attempt.

Complete failure – The system stopped after three unsuccessful attempts and recorded the failure.

I also tested invalid attendance records and duplicate entries.

Generated Files

weekly_report.csv – Contains the weekly attendance summary.

automation.log – Stores execution details and errors.

Note

This project uses sample attendance data and a mock service for demonstration. It is not connected to a real company attendance system.

Author
K. Shubhra