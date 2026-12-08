# References

> Open every link yourselves and confirm the facts you put on the slides.
> Add the date you accessed each source.

## SAST concepts
- OWASP - Source Code Analysis Tools: https://owasp.org/www-community/Source_Code_Analysis_Tools
- OWASP Top 10 (2021) - A03: Injection: https://owasp.org/Top10/A03_2021-Injection/
- OWASP Top 10 (2021) - A02: Cryptographic Failures: https://owasp.org/Top10/A02_2021-Cryptographic_Failures/
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP OS Command Injection Defense Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html

## Weakness definitions (CWE)
- CWE-89 SQL Injection: https://cwe.mitre.org/data/definitions/89.html
- CWE-78 OS Command Injection: https://cwe.mitre.org/data/definitions/78.html
- CWE-798 Hard-coded Credentials: https://cwe.mitre.org/data/definitions/798.html
- CWE-327 Broken or Risky Cryptographic Algorithm: https://cwe.mitre.org/data/definitions/327.html
- CWE-489 Active Debug Code: https://cwe.mitre.org/data/definitions/489.html

## Real-world incidents
- Equifax 2017 - CVE-2017-5638 (Apache Struts), NVD entry: https://nvd.nist.gov/vuln/detail/CVE-2017-5638
- U.S. GAO report GAO-18-559, "Data Protection: Actions Taken by Equifax and Federal Agencies in Response to the 2017 Breach" (search the title on gao.gov)
- Uber 2016 breach (AWS access key found in a code repository) - U.S. Federal Trade Commission press release about the Uber settlement (search "FTC Uber 2016 data breach settlement" on ftc.gov; add the exact link)

## Tools
- Semgrep documentation: https://semgrep.dev/docs/
- Semgrep taint mode: https://semgrep.dev/docs/writing-rules/data-flow/taint-mode/overview
- Bandit documentation: https://bandit.readthedocs.io/
- Python `ast` module (used by our Mini scanner): https://docs.python.org/3/library/ast.html
- Flask documentation: https://flask.palletsprojects.com/
- Werkzeug security helpers: https://werkzeug.palletsprojects.com/en/stable/utils/#module-werkzeug.security
- Python `subprocess` documentation: https://docs.python.org/3/library/subprocess.html
- Python `sqlite3` placeholders: https://docs.python.org/3/library/sqlite3.html
- GitHub Actions documentation: https://docs.github.com/en/actions

## Code origin (Academic Integrity)
- `vulnerable-code/app.py` - written by our group as a small teaching app; the weakness
  patterns (string-built SQL, `shell=True`, MD5, hardcoded secrets) are the standard
  textbook examples described in the OWASP sources above.
- `fixed-code/app.py` - our own fixes, explained line by line in the code comments.
- `sast-rules/python-security.yml` - our own Semgrep rules, written following the Semgrep documentation.
- `mini-sast/mini_sast.py` - our own small AST-based scanner (Python `ast` module).
- `sast-dashboard/` - our own dashboard (Flask) that calls Bandit and Semgrep.
- AI assistance: _state honestly here which parts you used an AI assistant for (e.g. initial
  structure and review) and that you reviewed and understood all of it._
