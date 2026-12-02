"""Employee Time and Attendance Calculator (#17), command-line Python version."""

from datetime import datetime, timedelta


def main():
    print("\nEMPLOYEE TIME AND ATTENDANCE CALCULATOR")
    try:
        employee = input("Employee name: ").strip()
        work_date = input("Work date (YYYY-MM-DD): ").strip()
        datetime.strptime(work_date, "%Y-%m-%d")
        start_text = input("Start time (HH:MM, 24-hour): ").strip()
        end_text = input("End time (HH:MM, 24-hour): ").strip()
        start = datetime.strptime(start_text, "%H:%M")
        end = datetime.strptime(end_text, "%H:%M")
        if end < start:
            end += timedelta(days=1)
        break_minutes = int(input("Unpaid break in minutes (default 0): ") or "0")
        regular_limit = float(input("Regular hours per shift (default 8): ") or "8")
        if not employee or break_minutes < 0 or regular_limit <= 0:
            raise ValueError("Employee name, break, or regular-hours limit is invalid.")
        worked_minutes = int((end - start).total_seconds() // 60) - break_minutes
        if worked_minutes <= 0:
            raise ValueError("The shift must be longer than the unpaid break.")
    except ValueError as error:
        print(f"Invalid information: {error}")
        return

    worked_hours = worked_minutes / 60
    regular_hours = min(worked_hours, regular_limit)
    overtime_hours = max(0, worked_hours - regular_limit)
    print("\nSHIFT SUMMARY")
    print(f"Employee: {employee}")
    print(f"Work date: {work_date}")
    print(f"Shift: {start_text} to {end_text}")
    print(f"Unpaid break: {break_minutes} minutes")
    print(f"Total hours worked: {worked_hours:.2f}")
    print(f"Regular hours: {regular_hours:.2f}")
    print(f"Overtime hours: {overtime_hours:.2f}")
    print("Rule: hours beyond the entered regular-hours limit count as overtime.")


if __name__ == "__main__":
    main()
