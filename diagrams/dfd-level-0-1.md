# Data Flow Diagrams: Smart Parking Management System

These diagrams render automatically on GitHub. Notation: rectangles are external entities, circles are processes, cylinders are data stores, and arrows are labelled data flows.

## Level 0: Context Diagram

```mermaid
flowchart LR
    DR[Driver]
    GO[Gate Operator]
    AD[Administrator]
    SYS(("0<br/>Smart Parking<br/>Management System"))

    DR -->|"Availability request"| SYS
    SYS -->|"Free slot information"| DR

    GO -->|"Login details"| SYS
    GO -->|"Vehicle entry details"| SYS
    GO -->|"Vehicle exit details"| SYS
    SYS -->|"Access granted or denied"| GO
    SYS -->|"Slot assignment or lot-full notice"| GO
    SYS -->|"Fee and receipt"| GO

    AD -->|"Login details"| SYS
    AD -->|"Slot and rate details"| SYS
    AD -->|"Report request"| SYS
    SYS -->|"Access granted or denied"| AD
    SYS -->|"Configuration confirmation"| AD
    SYS -->|"Occupancy and revenue reports"| AD
```

## Level 1: Decomposition of Process 0

```mermaid
flowchart LR
    DR[Driver]
    GO[Gate Operator]
    AD[Administrator]

    P1(("1.0<br/>Authenticate<br/>Users"))
    P2(("2.0<br/>Manage Slots<br/>and Rates"))
    P3(("3.0<br/>Show Slot<br/>Availability"))
    P4(("4.0<br/>Process<br/>Vehicle Entry"))
    P5(("5.0<br/>Process Exit<br/>and Fee"))
    P6(("6.0<br/>Generate<br/>Reports"))

    D1[("D1 Slots")]
    D2[("D2 Parking Sessions")]
    D3[("D3 Users")]
    D4[("D4 Rates")]

    GO -->|"Login details"| P1
    AD -->|"Login details"| P1
    P1 -->|"Access granted or denied"| GO
    P1 -->|"Access granted or denied"| AD
    D3 -->|"User records"| P1

    AD -->|"Slot and rate details"| P2
    P2 -->|"Configuration confirmation"| AD
    P2 -->|"Slot records"| D1
    P2 -->|"Rate records"| D4

    DR -->|"Availability request"| P3
    D1 -->|"Slot status"| P3
    P3 -->|"Free slot information"| DR

    GO -->|"Vehicle entry details"| P4
    D1 -->|"Free slot status"| P4
    P4 -->|"Slot marked occupied"| D1
    P4 -->|"New session record"| D2
    P4 -->|"Slot assignment or lot-full notice"| GO

    GO -->|"Vehicle exit details"| P5
    D2 -->|"Open session"| P5
    D4 -->|"Rate"| P5
    P5 -->|"Closed session and fee"| D2
    P5 -->|"Slot marked free"| D1
    P5 -->|"Fee and receipt"| GO

    AD -->|"Report request"| P6
    D2 -->|"Session history"| P6
    D1 -->|"Slot records"| P6
    P6 -->|"Occupancy and revenue reports"| AD
```

## Consistency check (Level 0 and Level 1)

- All external entities in Level 0 (Driver, Gate Operator, Administrator) appear in Level 1.
- All flows between entities and the system in Level 0 appear as flows between entities and processes in Level 1.
- Data stores connect only to processes, never directly to entities or to each other.
- Every process has at least one input and one output.

## Data stores

| ID | Name | Contents |
|---|---|---|
| D1 | Slots | Slot ID, zone, vehicle type, status (free, occupied, reserved, disabled) |
| D2 | Parking Sessions | Session ID, plate number, vehicle type, slot ID, entry time, exit time, fee |
| D3 | Users | User ID, name, role, hashed password |
| D4 | Rates | Vehicle type, rate per hour, rounding rule |
