
Secure Coding Best Practices
Treat all input as untrusted and validate it with allow lists
Use parameterized queries, never string concatenation for SQL
Avoid eval(), exec() and shell=True with user input
Hash passwords with bcrypt, scrypt, Argon2 or PBKDF2 and a unique salt
Keep secrets in environment variables or a secrets manager, not in source code
Apply least privilege to application and database accounts
Do not expose stack traces or internal details to users
Keep dependencies updated
Run static analyzers (for example Bandit) and peer code reviews regularly
Add negative security tests with malicious inputs
Methodology
Manual line-by-line code inspection
Dynamic attack testing to confirm each flaw
Remediation in secure_app.py
Re-running the same attacks to verify the fixes

Tested in the Sololearn Code Playground (Python 3).

Report

See Task3_Secure_Coding_Review.pdf for the complete report with findings, remediation steps, output comparison and screenshots.

Author

Kasturi Rajesh Mane CodeAlpha Cyber Security Internship
