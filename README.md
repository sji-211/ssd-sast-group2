# SAST: Static Application Security Testing

**Course:** CYSE303 - Secure Software Development
**Group:** group2   

## Group members

| Name | Student ID |
|------|-----------|
| Saja AlBalushi | 2316235 |
| Fatma AlJabri | 2316556 |

## Topic title

**SAST (Static Application Security Testing)** - finding security bugs in source code *before* the application runs.

## Short summary

SAST tools read the source code without running it and look for dangerous patterns, such as SQL built from user input, hardcoded passwords, weak hashing, and shell commands built from user input. The best ones follow **taint flow**: they track data from a **source** (user input, e.g. `request.form`) to a **sink** (a dangerous function, e.g. `conn.execute`). Because SAST works on code, it can run on every push, so bugs are found early, when they are cheapest to fix ("Shift Left").

For the demo we wrote a small Flask app with **five planted weaknesses**, attacked it, scanned its code with SAST tools, fixed it, and then re-scanned and re-attacked it.

| # | Weakness (CWE) | Vulnerable code | Fix |
|---|----------------|-----------------|-----|
| 1 | SQL Injection (CWE-89) | Query built with string concatenation | Parameterized query (`?`) |
| 2 | Command Injection (CWE-78) | `shell=True` with user input | Input allow-list and no shell |
| 3 | Hardcoded secrets (CWE-798) | Secret key and API key written in the code | Environment variables |
| 4 | Weak hashing (CWE-327) | MD5 for passwords | Salted, slow hash (`werkzeug.security`) |
| 5 | Debug mode (CWE-489) | `debug=True` | `debug=False` |

### Demo flow (Before -> After)

1. Run the vulnerable app and attack it: the login is bypassed and a command runs on the server (**attack succeeds**).
2. Scan the code with SAST tools: they report the weaknesses with line numbers, without running the app.
3. Show the fixed code (`fixed-code/app.py`, every fix is explained in a comment).
4. Re-scan the fixed code: findings drop from 14 to 3 (all 3 are LOW notes about using `subprocess`).
5. Run the same attack again: it is **blocked**.

## Tools / technologies used

- **Python 3 and Flask** - the demo application (with SQLite as the database)
- **Bandit** - ready-made SAST tool for Python
- **Mini AST scanner** (`mini-sast/mini_sast.py`) - our own SAST scanner written in Python: parse code into an AST, follow user input (taint), match rules, report line numbers
- **SAST Dashboard** (`sast-dashboard/`) - our own Flask web page: upload the vulnerable and the fixed file, see the findings of both scanners and compare them
- **Semgrep** - rule-based SAST tool. We wrote 5 rules (`sast-rules/python-security.yml`) and saved before/after reports (`sast-reports/`). Semgrep is not needed to run the demo, because some Windows computers block it.
- **exploit_demo.py** - our attack script used before and after the fix

## Repository structure

```
.
├── README.md
├── references.md
├── slides/               presentation.pdf (+ .pptx)
├── vulnerable-code/      app.py, exploit_demo.py, requirements.txt
├── fixed-code/           app.py, requirements.txt
├── mini-sast/            mini_sast.py
├── sast-dashboard/       dashboard.py, templates/, static/
├── sast-rules/           python-security.yml (Semgrep rules)
├── sast-reports/         before/after scan reports (JSON)
└── demo-video/           backup-demo.mp4 (or link below)
```

## How to run (Windows PowerShell, from the repository root)

Python 3.10 or newer is required. The commands call the project's own Python (`venv\Scripts\python.exe`), so there is no need to "activate" the environment.

### 0. One-time setup

```powershell
py -m venv venv
venv\Scripts\python.exe -m pip install flask requests bandit
```

### 1. Run the VULNERABLE version (port 5000) - keep this window open

```powershell
cd vulnerable-code
..\venv\Scripts\python.exe app.py
```

### 2. Attack it (new window, repository root) - expect "ATTACK SUCCEEDED"

```powershell
venv\Scripts\python.exe vulnerable-code\exploit_demo.py
```

### 3. Scan the vulnerable code with SAST (the app is not run)

```powershell
venv\Scripts\python.exe mini-sast\mini_sast.py vulnerable-code\app.py
venv\Scripts\python.exe -m bandit -q vulnerable-code\app.py
```

### 4. Run the FIXED version (port 5001) - keep this window open

```powershell
cd fixed-code
..\venv\Scripts\python.exe app.py
```

### 5. Attack the fixed version with the same script - expect "ATTACK BLOCKED"

```powershell
venv\Scripts\python.exe vulnerable-code\exploit_demo.py http://127.0.0.1:5001
```

### 6. Re-scan the fixed code

```powershell
venv\Scripts\python.exe mini-sast\mini_sast.py fixed-code\app.py
venv\Scripts\python.exe -m bandit -q fixed-code\app.py
```

Valid login on the fixed app: username `admin`, password `Adm1n#Secret`.

### Expected SAST results

| | Mini AST scanner | Bandit | Total |
|---|---|---|---|
| Vulnerable code | 6 | 8 | 14 |
| Fixed code | 0 | 3 (LOW) | 3 |

The total counts every report, so the same weakness found by both tools is counted twice. The 3 notes left on the fixed code are LOW notes about using `subprocess` (the fixed code uses no shell and validates the input first).

### SAST Dashboard (port 5050)

```powershell
venv\Scripts\python.exe sast-dashboard\dashboard.py
```

Open <http://127.0.0.1:5050>, choose **Compare two versions**, upload `vulnerable-code/app.py` as BEFORE and `fixed-code/app.py` as AFTER. The dashboard needs the `mini-sast` folder next to it.

## Backup demo video

- Link: _paste the YouTube / Google Drive link here_ (or see `demo-video/backup-demo.mp4`)

## Safety note

The vulnerable app is intentionally insecure. Run it only on your own computer (`127.0.0.1`) and never deploy it. The attack script only targets the local demo app.
