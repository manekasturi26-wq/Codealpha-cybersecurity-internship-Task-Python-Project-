import sqlite3, hashlib, subprocess

SECRET_KEY = "admin123"  # hardcoded secret

def setup_db():
    conn = sqlite3.connect(":memory:")
    pw = hashlib.md5("pass123".encode()).hexdigest()  # weak hash
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conn.execute("INSERT INTO users (username, password) VALUES ('admin', '%s')" % pw)
    return conn

def login(conn, username, password):
    hashed = hashlib.md5(password.encode()).hexdigest()
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + hashed + "'"
    return conn.execute(query).fetchone()  # SQL injection

def calculate(expr):
    return eval(expr)  # code injection

def ping_host(host):
    return subprocess.getoutput("echo pinging " + host)  # command injection

if __name__ == "__main__":
    conn = setup_db()
    print("1) Normal login   :", login(conn, "admin", "pass123"))
    print("2) Wrong password :", login(conn, "admin", "wrong"))
    print("3) SQL Injection  :", login(conn, "admin' --", "anything"))
    print("4) eval attack    :", calculate("__import__('os').getcwd()"))
    print("5) Cmd injection  :", ping_host("google.com; whoami"))
