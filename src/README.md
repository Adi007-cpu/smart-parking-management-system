# Prototype: Smart Parking Management System

A small working prototype of the core scenario: show free slots, log vehicle entry and exit, reserve a slot, calculate the fee, and report occupancy and revenue. A simulator button stands in for slot sensors, so no hardware is needed.

**Stack:** FastAPI (Python) backend, SQLite database (file created automatically), single-page HTML/JavaScript frontend.
The production design in `diagrams/architecture.md` uses React and PostgreSQL. This prototype uses SQLite and plain HTML to keep setup to a few commands.

## Run it

Needs Python 3.10 or newer.

```bash
cd src
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Open http://127.0.0.1:8000 in a browser. The database `backend/parking.db` is created on first run with 10 slots (A1-A2 accessible, A3-A10 regular) and a rate of Rs 20 per hour.

Admin actions (report, add slot, set rate) need the admin key. The demo default is `demo-admin`; set your own with the `ADMIN_KEY` environment variable. This is a prototype: there is no full login system.

## Main scenario (demo)

1. Open the page and see free, occupied and reserved slots.
2. Enter a plate and press **Log entry**: a slot is allocated automatically.
3. Enter the same plate and press **Log exit and pay**: the fee is calculated (minimum one hour) and the slot is freed.
4. Fill the lot (or use **Simulate sensor event**) and try another entry: the **lot full** error is shown.
5. Reserve a slot with **Reserve a slot**, then log entry with the same plate: the reserved slot is used.

## API

| Method | Path | Purpose |
|---|---|---|
| GET | /api/slots | Free, occupied and reserved slots (plate numbers are not shown) |
| POST | /api/entry | Log entry and allocate a slot |
| POST | /api/exit | Log exit, calculate fee, free the slot |
| POST | /api/book | Reserve a free slot for a plate |
| POST | /api/simulate | Random entry or exit, standing in for sensors |
| POST | /api/admin/slots | Add a slot (admin) |
| PUT | /api/admin/rate | Set hourly rate (admin) |
| GET | /api/admin/report | Occupancy and revenue report (admin) |

## Known limitations

- No login system; admin actions use one shared demo key.
- Payment is simulated: the fee is calculated and shown but no money is taken.
- SQLite handles one writer at a time, which is fine for a demo but would not scale.
- Plate numbers are stored for active and past tickets; a real system needs a retention rule (see `report/ethics-table.md`).
