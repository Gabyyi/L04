# Bug reports for exercise4.py

Line: 4
Problem: Hardcoded administrator password in source code, exposing sensitive credentials to anyone with access to the source file.
Example: The value "admin123" is directly stored in the source code, making it easy for attackers to discover the admin password without authentication.
Fix: Replace the hardcoded password with a secure environment variable. Import os and use os.getenv to retrieve the password from environment configuration:
```python
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
```

Line: 14
Problem: SQL injection vulnerability due to direct string interpolation of user-controlled input into SQL query.
Example: If a user inputs `username = "alice'; DROP TABLE users; --`, the query becomes `SELECT * FROM users WHERE username = 'alice'; DROP TABLE users; --'`, which could drop the users table if executed in a vulnerable database environment.
Fix: Use parameterized query to safely pass the username:
```python
return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
```
