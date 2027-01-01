# gradebook-service

The department's gradebook. Records students, assessments and marks; reports percentages.

```bash
python3 gradebook.py          # http://localhost:8000
```

```bash
curl -X POST localhost:8000/students     -d '{"id":"S1","name":"Ayesha"}'
curl -X POST localhost:8000/assessments  -d '{"id":"A1","title":"Quiz 1","weight":"10","total":"20"}'
curl -X POST localhost:8000/marks        -d '{"student":"S1","assessment":"A1","score":"15"}'
curl localhost:8000/students/S1
curl localhost:8000/report
```

It works. That is the only claim made for it.

# Gradebook Service

## Setup

Follow these five commands to set up the project.

**1. Create virtual environment**

```powershell
python -m venv .venv
```

**2. Activate virtual environment (Windows PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**3. Install pinned dependencies**

```powershell
python -m pip install -r requirements.txt
```

**4. Install the project**

```powershell
python -m pip install -e . --no-deps
```

**5. Run tests**

```powershell
python -m pytest
```

@'

# Open Ended Lab: Attendance Tracker

This project also includes an Attendance Tracker module in
`attendance_tracker.py`.

## Features

- Stores attendance using the `AttendanceRecord` dataclass.
- Validates student names and class counts.
- Calculates attendance percentages.
- Checks exam eligibility using a minimum attendance percentage.
- Saves attendance data as JSON through an injected writer function.

## Example usage

```python
from attendance_tracker import (
    AttendanceRecord,
    calculate_percentage,
    is_exam_eligible,
    save_attendance,
)

record = AttendanceRecord(
    student_name="Ayesha",
    total_classes=20,
    attended_classes=16,
)

percentage = calculate_percentage(record)
eligible = is_exam_eligible(record)

def display_saved_data(data: str) -> None:
    print(data)

save_attendance(record, display_saved_data)