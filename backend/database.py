import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any

DB_FILE = "complaints.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS complaints (
            id TEXT PRIMARY KEY,
            customer_name TEXT,
            text TEXT,
            category TEXT,
            priority TEXT,
            sla_deadline TEXT,
            status TEXT,
            team_routed_to TEXT,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_complaint(complaint: Dict[str, Any]):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO complaints 
        (id, customer_name, text, category, priority, sla_deadline, status, team_routed_to, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        complaint["id"],
        complaint["customer_name"],
        complaint["text"],
        complaint["category"],
        complaint["priority"],
        complaint["sla_deadline"],
        complaint["status"],
        complaint["team_routed_to"],
        complaint.get("created_at", datetime.now().isoformat())
    ))
    conn.commit()
    conn.close()

def get_all_complaints(team: str = None) -> List[Dict[str, Any]]:
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    if team:
        cursor.execute('SELECT * FROM complaints WHERE team_routed_to = ? ORDER BY created_at DESC LIMIT 500', (team,))
    else:
        cursor.execute('SELECT * FROM complaints ORDER BY created_at DESC LIMIT 500')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
