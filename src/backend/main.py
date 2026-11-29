"""Smart Parking Management System - prototype backend (FastAPI + SQLite)."""
import math
import os
import random
import re
import sqlite3
import string
from datetime import datetime, timezone
from pathlib import Path

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

DB_PATH = Path(os.environ.get("PARKING_DB", Path(__file__).with_name("parking.db")))
INDEX = Path(__file__).resolve().parent.parent / "frontend" / "index.html"
ADMIN_KEY = os.environ.get("ADMIN_KEY", "demo-admin")  # demo only; change for any real use
PLATE_RE = re.compile(r"^[A-Z0-9]{4,12}$")

app = FastAPI(title="Smart Parking Management System")


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as c:
        c.executescript(
            """
            CREATE TABLE IF NOT EXISTS slots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                label TEXT UNIQUE NOT NULL,
                kind TEXT NOT NULL DEFAULT 'regular',      -- regular | accessible
                status TEXT NOT NULL DEFAULT 'free',       -- free | occupied | reserved
                reserved_for TEXT
            );
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                plate TEXT NOT NULL,
                slot_id INTEGER NOT NULL,
                entry_time TEXT NOT NULL,
                exit_time TEXT,
                fee REAL
            );
            CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
            """
        )
        c.execute("INSERT OR IGNORE INTO settings VALUES ('rate', '20')")
        if c.execute("SELECT COUNT(*) FROM slots").fetchone()[0] == 0:
            for i in range(1, 11):
                c.execute(
                    "INSERT INTO slots (label, kind) VALUES (?, ?)",
                    (f"A{i}", "accessible" if i <= 2 else "regular"),
                )


init_db()


class PlateIn(BaseModel):
    plate: str
    accessible: bool = False


class SlotIn(BaseModel):
    label: str
    kind: str = "regular"


class RateIn(BaseModel):
    rate: float


def clean_plate(raw: str) -> str:
    plate = re.sub(r"\s+", "", raw).upper()
    if not PLATE_RE.match(plate):
        raise HTTPException(400, "Invalid plate number (4-12 letters or digits)")
    return plate


def require_admin(x_admin_key: str = Header(default="")):
    if x_admin_key != ADMIN_KEY:
        raise HTTPException(401, "Admin key required")


@app.get("/")
def index():
    return FileResponse(INDEX)


@app.get("/api/slots")
def list_slots():
    # Plate numbers are deliberately not exposed here (privacy).
    with db() as c:
        rows = c.execute("SELECT label, kind, status FROM slots ORDER BY id").fetchall()
    slots = [dict(r) for r in rows]
    return {
        "total": len(slots),
        "free": sum(s["status"] == "free" for s in slots),
        "slots": slots,
    }


@app.post("/api/entry")
def vehicle_entry(body: PlateIn):
    plate = clean_plate(body.plate)
    with db() as c:
        if c.execute(
            "SELECT 1 FROM tickets WHERE plate = ? AND exit_time IS NULL", (plate,)
        ).fetchone():
            raise HTTPException(409, "Vehicle is already inside")
        slot = c.execute(
            "SELECT * FROM slots WHERE status = 'reserved' AND reserved_for = ?", (plate,)
        ).fetchone()
        if not slot:
            kind = "accessible" if body.accessible else "regular"
            slot = c.execute(
                "SELECT * FROM slots WHERE status = 'free' AND kind = ? ORDER BY id LIMIT 1",
                (kind,),
            ).fetchone()
        if not slot:
            raise HTTPException(409, "Lot full: no free slot available")
        now = datetime.now(timezone.utc).isoformat()
        c.execute(
            "UPDATE slots SET status = 'occupied', reserved_for = NULL WHERE id = ?",
            (slot["id"],),
        )
        cur = c.execute(
            "INSERT INTO tickets (plate, slot_id, entry_time) VALUES (?, ?, ?)",
            (plate, slot["id"], now),
        )
    return {"ticket_id": cur.lastrowid, "slot": slot["label"], "entry_time": now}


@app.post("/api/exit")
def vehicle_exit(body: PlateIn):
    plate = clean_plate(body.plate)
    with db() as c:
        t = c.execute(
            "SELECT * FROM tickets WHERE plate = ? AND exit_time IS NULL", (plate,)
        ).fetchone()
        if not t:
            raise HTTPException(404, "No active ticket for this plate")
        rate = float(c.execute("SELECT value FROM settings WHERE key = 'rate'").fetchone()[0])
        now = datetime.now(timezone.utc)
        seconds = (now - datetime.fromisoformat(t["entry_time"])).total_seconds()
        hours = max(1, math.ceil(seconds / 3600))  # minimum one hour billed
        fee = hours * rate
        c.execute(
            "UPDATE tickets SET exit_time = ?, fee = ? WHERE id = ?",
            (now.isoformat(), fee, t["id"]),
        )
        c.execute("UPDATE slots SET status = 'free' WHERE id = ?", (t["slot_id"],))
    return {"plate": plate, "hours_billed": hours, "fee": fee}


@app.post("/api/book")
def book_slot(body: PlateIn):
    plate = clean_plate(body.plate)
    with db() as c:
        if c.execute("SELECT 1 FROM slots WHERE reserved_for = ?", (plate,)).fetchone():
            raise HTTPException(409, "This plate already has a booking")
        kind = "accessible" if body.accessible else "regular"
        slot = c.execute(
            "SELECT * FROM slots WHERE status = 'free' AND kind = ? ORDER BY id LIMIT 1",
            (kind,),
        ).fetchone()
        if not slot:
            raise HTTPException(409, "No free slot available to reserve")
        c.execute(
            "UPDATE slots SET status = 'reserved', reserved_for = ? WHERE id = ?",
            (plate, slot["id"]),
        )
    return {"slot": slot["label"]}


@app.post("/api/admin/slots", dependencies=[Depends(require_admin)])
def add_slot(body: SlotIn):
    label = body.label.strip()[:10]
    if not label:
        raise HTTPException(400, "Slot label is required")
    if body.kind not in ("regular", "accessible"):
        raise HTTPException(400, "Kind must be regular or accessible")
    with db() as c:
        try:
            c.execute("INSERT INTO slots (label, kind) VALUES (?, ?)", (label, body.kind))
        except sqlite3.IntegrityError:
            raise HTTPException(409, "Slot label already exists")
    return {"ok": True}


@app.put("/api/admin/rate", dependencies=[Depends(require_admin)])
def set_rate(body: RateIn):
    if body.rate <= 0:
        raise HTTPException(400, "Rate must be positive")
    with db() as c:
        c.execute("UPDATE settings SET value = ? WHERE key = 'rate'", (str(body.rate),))
    return {"rate": body.rate}


@app.get("/api/admin/report", dependencies=[Depends(require_admin)])
def report():
    with db() as c:
        counts = {
            r["status"]: r["n"]
            for r in c.execute("SELECT status, COUNT(*) AS n FROM slots GROUP BY status")
        }
        total = sum(counts.values())
        revenue = c.execute(
            "SELECT COALESCE(SUM(fee), 0) FROM tickets WHERE exit_time IS NOT NULL"
        ).fetchone()[0]
        visits = c.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        rate = float(c.execute("SELECT value FROM settings WHERE key = 'rate'").fetchone()[0])
    occupied = counts.get("occupied", 0)
    return {
        "total_slots": total,
        "free": counts.get("free", 0),
        "occupied": occupied,
        "reserved": counts.get("reserved", 0),
        "occupancy_percent": round(100 * occupied / total, 1) if total else 0,
        "completed_revenue": revenue,
        "total_visits": visits,
        "rate_per_hour": rate,
    }


@app.post("/api/simulate")
def simulate_sensor_event():
    """Stands in for sensors: randomly creates an entry or an exit event."""
    with db() as c:
        active = [r["plate"] for r in c.execute("SELECT plate FROM tickets WHERE exit_time IS NULL")]
    if active and random.random() < 0.4:
        return {"event": "exit", **vehicle_exit(PlateIn(plate=random.choice(active)))}
    plate = (
        "KA"
        + "".join(random.choices(string.digits, k=2))
        + "".join(random.choices(string.ascii_uppercase, k=2))
        + "".join(random.choices(string.digits, k=4))
    )
    return {"event": "entry", **vehicle_entry(PlateIn(plate=plate))}
