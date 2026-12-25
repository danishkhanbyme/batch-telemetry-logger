import csv
import io
import sqlite3
from datetime import datetime
from flask import Flask, jsonify, render_template, request, Response

app = Flask(__name__)
DB = "logs.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


with get_db() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            line_id TEXT,
            item_count INTEGER,
            status TEXT,
            fault_code TEXT,
            acked INTEGER DEFAULT 0,
            created_at TEXT
        )
    """)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/telemetry", methods=["POST"])
def ingest():
    d = request.json
    with get_db() as conn:
        conn.execute(
            "INSERT INTO telemetry (line_id, item_count, status, fault_code, created_at) VALUES (?,?,?,?,?)",
            (
                d["line_id"],
                d["item_count"],
                d["status"],
                d.get("fault_code", ""),
                datetime.now().isoformat(),
            ),
        )
    return jsonify({"ok": True}), 201


@app.route("/api/summary")
def summary():
    with get_db() as conn:
        total = conn.execute(
            "SELECT COALESCE(SUM(item_count),0) AS c FROM telemetry"
        ).fetchone()["c"]
        faults = conn.execute(
            "SELECT * FROM telemetry WHERE fault_code != '' ORDER BY id DESC LIMIT 20"
        ).fetchall()
        latest = conn.execute(
            "SELECT * FROM telemetry ORDER BY id DESC LIMIT 1"
        ).fetchone()
    return jsonify({
        "total_count": total,
        "status": latest["status"] if latest else "IDLE",
        "latest_fault": latest["fault_code"] if latest else "",
        "faults": [dict(r) for r in faults],
    })


@app.route("/api/ack/<int:row_id>", methods=["POST"])
def ack_fault(row_id):
    with get_db() as conn:
        conn.execute("UPDATE telemetry SET acked=1 WHERE id=?", (row_id,))
    return jsonify({"ok": True})


@app.route("/export.csv")
def export_csv():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM telemetry ORDER BY id DESC").fetchall()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["id", "line_id", "item_count", "status", "fault_code", "acked", "created_at"])
    for r in rows:
        writer.writerow([
            r["id"],
            r["line_id"],
            r["item_count"],
            r["status"],
            r["fault_code"],
            r["acked"],
            r["created_at"],
        ])
    return Response(
        buf.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=shift_report.csv"},
    )
@app.route("/api/logs")
def api_logs():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, line_id, item_count, status, fault_code, acked, created_at "
            "FROM telemetry ORDER BY id DESC LIMIT 50"
        ).fetchall()
    return jsonify([dict(r) for r in rows])
@app.route("/api/ack/<int:row_id>", methods=["POST"])
def ack_log(row_id):
    with get_db() as conn:
        conn.execute("UPDATE telemetry SET acked = 1 WHERE id = ?", (row_id,))
        conn.commit()
    return jsonify({"ok": True, "id": row_id})
@app.route("/api/ack_all", methods=["POST"])
def ack_all():
    with get_db() as conn:
        conn.execute("UPDATE telemetry SET acked = 1 WHERE status = 'FAULT' AND acked = 0")
        conn.commit()
    return jsonify({"ok": True})
if __name__ == "__main__":
    app.run(debug=True) 
