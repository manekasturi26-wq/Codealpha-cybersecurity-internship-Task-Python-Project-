import sqlite3, hashlib, os, re, ast, operator, hmac, subprocess

SECRET_KEY = os.environ.get("APP_SECRET_KEY", "")  # read from environment variable

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000).hex()

def setup_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, salt BLOB)")
    salt = os.urandom(16)
    conn.execute("INSERT INTO users (username, password, salt) VALUES (?, ?, ?)",
                 ("admin", hash_password("pass123", salt), salt))
    return conn

def login(conn, username, password):
    row = conn.execute("SELECT password, salt FROM users WHERE username = ?", (username,)).fetchone()
    if row is None:
        return False
    return hmac.compare_digest(row[0], hash_password(password, row[1]))

OPS = {ast.Add: operator.add, ast.Sub: operator.sub,
       ast.Mult: operator.mul, ast.Div: operator.truediv}

def safe_calc(expr):
    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](ev(node.left), ev(node.right))
        raise ValueError("Invalid expression")
    return ev(ast.parse(expr, mode="eval"))

def ping_host(host):
    if not re.fullmatch(r"[A-Za-z0-9.\-]{1,253}", host):
        return "Invalid host rejected"
    return subprocess.run(["echo", "pinging", host], capture_output=True, text=True).stdout.strip()

if __name__ == "__main__":
    conn = setup_db()
    print("1) Normal login   :", login(conn, "admin", "pass123"))
    print("2) Wrong password :", login(conn, "admin", "wrong"))
    print("3) SQL Injection  :", login(conn, "admin' --", "anything"))
    try:
        print("4) eval attack    :", safe_calc("__import__('os').getcwd()"))
    except ValueError as e:
        print("4) eval attack    : Blocked ->", e)
    print("5) Cmd injection  :", ping_host("google.com; whoami"))
    print("6) Safe calc      :", safe_calc("10 + 5 * 2"))
