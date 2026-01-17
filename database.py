import sqlite3
from config import Config

conn = sqlite3.connect(Config.DB_PATH, check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    auth_start INTEGER,
    auth_end INTEGER,
    delay INTEGER DEFAULT 5
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS groups (
    user_id INTEGER,
    chat_id INTEGER,
    PRIMARY KEY (user_id, chat_id)
)
""")

conn.commit()

def get_user(uid):
    cur.execute("SELECT * FROM users WHERE user_id=?", (uid,))
    return cur.fetchone()

def add_user(uid, start, end, delay=5):
    cur.execute("REPLACE INTO users VALUES (?,?,?,?)", (uid, start, end, delay))
    conn.commit()

def set_delay(uid, delay):
    cur.execute("UPDATE users SET delay=? WHERE user_id=?", (delay, uid))
    conn.commit()

def add_gc(uid, chat):
    cur.execute("INSERT OR IGNORE INTO groups VALUES (?,?)", (uid, chat))
    conn.commit()

def remove_gc(uid, chat):
    cur.execute("DELETE FROM groups WHERE user_id=? AND chat_id=?", (uid, chat))
    conn.commit()

def list_gcs(uid):
    cur.execute("SELECT chat_id FROM groups WHERE user_id=?", (uid,))
    return [x[0] for x in cur.fetchall()]

def gc_count(uid):
    cur.execute("SELECT COUNT(*) FROM groups WHERE user_id=?", (uid,))
    return cur.fetchone()[0]

def all_groups():
    cur.execute("SELECT user_id, chat_id FROM groups")
    return cur.fetchall()