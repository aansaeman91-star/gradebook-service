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

![CI](https://github.com/aansaeman91-star/gradebook-service/actions/workflows/ci.yml/badge.svg)