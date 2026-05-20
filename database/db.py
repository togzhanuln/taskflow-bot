import sqlite3

# создаём/подключаем базу
conn = sqlite3.connect("tasks.db", check_same_thread=False)
cursor = conn.cursor()

# создаём таблицу (если её нет)
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    task TEXT NOT NULL,
    deadline TEXT DEFAULT 'No deadline',
    status TEXT DEFAULT 'pending'
)
""")

conn.commit()


# =========================
# ➕ ADD TASK
# =========================
def add_task_db(user_id, task, deadline="No deadline"):
    cursor.execute("""
        INSERT INTO tasks (user_id, task, deadline, status)
        VALUES (?, ?, ?, 'pending')
    """, (user_id, task, deadline))

    conn.commit()


# =========================
# 📋 GET TASKS
# =========================
def get_tasks_db(user_id):
    cursor.execute("""
        SELECT id, task, deadline, status
        FROM tasks
        WHERE user_id=?
        ORDER BY id ASC
    """, (user_id,))

    return cursor.fetchall()


# =========================
# 🗑 DELETE TASK
# =========================
def delete_task_db(task_id, user_id):
    cursor.execute("""
        DELETE FROM tasks
        WHERE id=? AND user_id=?
    """, (task_id, user_id))

    conn.commit()


# =========================
# ✅ MARK AS DONE
# =========================
def mark_done_db(task_id, user_id):
    cursor.execute("""
        UPDATE tasks
        SET status='done'
        WHERE id=? AND user_id=?
    """, (task_id, user_id))

    conn.commit()


# =========================
# 📊 STATS
# =========================
def stats_db(user_id):
    cursor.execute("""
        SELECT COUNT(*) FROM tasks WHERE user_id=?
    """, (user_id,))
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM tasks
        WHERE user_id=? AND status='done'
    """, (user_id,))
    done = cursor.fetchone()[0]

    pending = total - done

    return total, done, pending