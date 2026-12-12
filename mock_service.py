
def send_report(report, fail_attempts=0, max_retries=3):

    print("\nConnecting to mock attendance service...")

    for attempt in range(1, max_retries + 1):

        print(f"Attempt {attempt} of {max_retries}")

        if attempt <= fail_attempts:
            print("Mock service failed. Retrying...")
            continue

        print("Mock service accepted the report!")
        print("Number of employee-week reports:", len(report))

        return True

    print("All retry attempts failed.")
    return False
