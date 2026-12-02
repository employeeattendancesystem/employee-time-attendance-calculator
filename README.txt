Employee Time and Attendance Calculator (#17)

Web/PWA source files: index.html, style.css, app.js, manifest.json, service-worker.js, and app icons.
Python source: employee_time_attendance_calculator.py (standalone command-line version).

Calculation: subtract unpaid break time from the shift. If end time is earlier than start time, treat the end as the next day. Hours up to the chosen regular-hours limit are regular; any remaining hours are overtime. The default limit is 8 hours and can be changed in the app.

For GitHub Pages, upload the files to the repository root and set Pages to deploy from main / root. Open the HTTPS website once while online to cache the app for offline use. Shift records are saved locally on that device.
