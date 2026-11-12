# DFD Level 2: Process 5.0 Process Exit and Fee

Level 2 decomposes process 5.0 from the Level 1 diagram. Its inputs and outputs match Level 1 exactly (balanced).

**Level 1 flows of process 5.0:**
- In: Vehicle exit details (Gate Operator), Open session (D2), Rate (D4)
- Out: Closed session and fee (D2), Slot marked free (D1), Fee and receipt (Gate Operator)

```mermaid
flowchart LR
    GO[Gate Operator]
    D1[("D1 Slots")]
    D2[("D2 Parking Sessions")]
    D4[("D4 Rates")]

    P51(("5.1<br/>Find Open<br/>Session"))
    P52(("5.2<br/>Calculate<br/>Duration"))
    P53(("5.3<br/>Calculate<br/>Fee"))
    P54(("5.4<br/>Close Session<br/>and Free Slot"))
    P55(("5.5<br/>Generate<br/>Receipt"))

    GO -->|"Vehicle exit details"| P51
    D2 -->|"Open session"| P51
    P51 -->|"Session with entry time"| P52
    P52 -->|"Stay duration"| P53
    D4 -->|"Rate"| P53
    P53 -->|"Fee amount"| P54
    P54 -->|"Closed session and fee"| D2
    P54 -->|"Slot marked free"| D1
    P54 -->|"Completed session details"| P55
    P55 -->|"Fee and receipt"| GO
```

## Process descriptions

| Process | Description |
|---|---|
| 5.1 Find Open Session | Takes the plate number from the operator and finds the vehicle's open session. If none exists, the exit is rejected. |
| 5.2 Calculate Duration | Stay duration = exit time minus entry time, rounded up to the next full hour. |
| 5.3 Calculate Fee | Fee = billable hours x hourly rate for the vehicle type (rate read from D4). |
| 5.4 Close Session and Free Slot | Stores exit time and fee on the session, marks it closed, and sets the slot status to free. |
| 5.5 Generate Receipt | Produces a receipt with plate number, slot, entry time, exit time, duration and fee. |

# Data Dictionary

## Data stores

| Store | Field | Type | Description |
|---|---|---|---|
| D1 Slots | slot_id | text (key) | Unique slot code, for example A-12 |
| | zone | text | Zone of the lot (A, B, C) |
| | vehicle_type | text | two_wheeler, car, or reserved_accessible |
| | status | text | free, occupied, reserved, disabled |
| D2 Parking Sessions | session_id | integer (key) | Unique session number |
| | plate_number | text | Vehicle registration number |
| | vehicle_type | text | two_wheeler or car |
| | slot_id | text (foreign key) | Slot assigned at entry |
| | entry_time | date-time | Time of entry |
| | exit_time | date-time | Time of exit, empty while open |
| | fee | decimal | Fee in rupees, empty while open |
| | status | text | open or closed |
| D3 Users | user_id | integer (key) | Unique user number |
| | name | text | Staff name |
| | role | text | admin or gate_operator |
| | password_hash | text | Hashed password, never the plain password |
| D4 Rates | vehicle_type | text (key) | Vehicle type the rate applies to |
| | rate_per_hour | decimal | Charge per billable hour in rupees |
| | rounding_rule | text | round_up_to_hour |

## Data flows

| Data flow | Contents |
|---|---|
| Login details | username, password |
| Vehicle entry details | plate_number, vehicle_type, entry_time |
| Vehicle exit details | plate_number, exit_time |
| Slot assignment or lot-full notice | slot_id, zone, or a "no free slot" message |
| Fee and receipt | plate_number, slot_id, entry_time, exit_time, duration, fee |
| Slot and rate details | slot_id, zone, vehicle_type, status, rate_per_hour |
| Availability request | optional zone, optional vehicle_type |
| Free slot information | count of free slots, list of free slot_id values by zone |
| Report request | report type, date range |
| Occupancy and revenue reports | hourly occupancy, daily totals, revenue |
