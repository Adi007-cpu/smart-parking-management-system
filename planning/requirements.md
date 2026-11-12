# Requirements and Scope: Smart Parking Management System

**Project:** Smart Parking Management System (Team 8)
**Problem statement:** Provide information about available parking slots and manage vehicle entry/exit.
**Delivery:** Software prototype with simulated entry/exit and slot data (no physical sensors or hardware).
**Submission date:** 15 November 2026

---

## 1. Introduction

Parking lots on campuses and in small commercial buildings are usually managed with paper registers or a guard who tracks vehicles by hand. Drivers do not know whether a slot is free until they arrive, entry and exit records are error-prone, and fees are calculated manually. This project defines a software system that gives drivers live slot availability, helps gate staff record vehicle entry and exit quickly, calculates parking fees automatically, and gives the administrator a clear picture of how the lot is being used.

## 2. Problem Statement

Manual parking management leads to four main problems:

1. **No visibility:** drivers circle the lot looking for a free slot, wasting time and fuel and causing congestion at the gate.
2. **Unreliable records:** handwritten entry/exit logs have missing, duplicate or wrong entries, so disputes about duration and fees are common.
3. **Fee errors and leakage:** fees are calculated by hand, so they are inconsistent and some are never collected.
4. **No data for decisions:** the manager cannot see peak hours, average stay or revenue, and so cannot plan slots or pricing.

## 3. Objectives

- O1: Show the current number and location of free parking slots at any time.
- O2: Record every vehicle entry and exit with a time stamp and assigned slot.
- O3: Calculate the parking fee automatically from the stay duration and the configured rate.
- O4: Let the administrator configure slots and rates and view occupancy and revenue reports.
- O5: Restrict each function to the right type of user.

## 4. Stakeholders

| Stakeholder | Role | Main interest |
|---|---|---|
| Driver / vehicle owner | End user | Find a free slot quickly, know the fee, get a correct receipt |
| Gate operator / guard | Primary operator | Record entry and exit quickly with few errors, handle a full lot |
| Parking administrator / manager | System owner | Configure slots and rates, view occupancy and revenue, control access |
| Institution management | Sponsor | Reduce congestion and disputes, collect fees reliably, safe use of data |
| Project team | Developers | Clear scope, deliverable within the time available |

## 5. Scope

### 5.1 In scope

- Live display of free and occupied slots, by zone and vehicle type
- Registration of vehicle entry (plate number, vehicle type, time) and allocation of a free slot
- Registration of vehicle exit, fee calculation and receipt
- Handling of a full lot and of reserved slots (for example, disabled-access slots)
- Administrator functions: add, edit and disable slots; set rates; manage users
- Occupancy and revenue reports (daily and by hour)
- Login with role-based access (Administrator, Gate Operator)
- Simulated data source that stands in for entry/exit sensors

### 5.2 Out of scope

- Physical hardware: sensors, barriers, cameras, number-plate recognition devices
- Online payment gateway integration (fee is calculated and recorded; payment is recorded as cash/other)
- Mobile application (a responsive web interface is sufficient)
- Multi-city or multi-branch management
- Advanced prediction or dynamic pricing

## 6. Assumptions and Constraints

- Data for slots, entries and exits is produced by a simulator that uses the same interface a real sensor would use.
- The prototype serves one parking lot with several zones.
- One month for the full project, of which the last 9 days were available for documentation and delivery.
- Team of four with a single lead; free tools only (GitHub, Google Sheets, draw.io).
- Vehicle plate numbers are personal data and are handled according to Section 7 (non-functional requirements) and the ethics table.

## 7. Functional Requirements

Priority uses MoSCoW: **M**ust, **S**hould, **C**ould.

| ID | Requirement | Actor | Priority |
|---|---|---|---|
| FR1 | The system shall display the number of free and occupied slots, and the status of each slot, in real time. | Driver, Admin | M |
| FR2 | The system shall let a user filter free slots by zone and vehicle type. | Driver | S |
| FR3 | The system shall record a vehicle entry with plate number, vehicle type and entry time. | Gate Operator | M |
| FR4 | The system shall automatically allocate a free slot that matches the vehicle type and show it to the operator. | System | M |
| FR5 | The system shall display a "lot full" message and refuse entry when no slot of the required type is free. | System | M |
| FR6 | The system shall record a vehicle exit with exit time and free the allocated slot. | Gate Operator | M |
| FR7 | The system shall calculate the fee from the stay duration and the configured rate, and generate a receipt. | System | M |
| FR8 | The administrator shall be able to add, edit, disable and reserve slots. | Admin | M |
| FR9 | The administrator shall be able to set and change rates per vehicle type and per hour. | Admin | M |
| FR10 | The administrator shall be able to view occupancy and revenue reports by day and by hour. | Admin | S |
| FR11 | The system shall require login and restrict functions by role (Administrator, Gate Operator). | All staff | M |
| FR12 | The system shall prevent the same vehicle from being registered as entered twice without an exit. | System | S |
| FR13 | The system shall allow the operator to correct a wrong entry (with the correction logged). | Gate Operator | C |
| FR14 | The system shall accept entry/exit events from a simulator through the same interface used by manual entry. | System | S |

## 8. Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR1 | Performance | A change in slot status shall appear on the availability display within 2 seconds. |
| NFR2 | Performance | Recording an entry or exit shall take no more than 3 seconds at the gate. |
| NFR3 | Usability | A gate operator with no training shall be able to record an entry in 3 steps or fewer. |
| NFR4 | Security | Passwords shall be stored hashed; staff functions shall be available only after login. |
| NFR5 | Privacy | Plate numbers shall be stored only as long as needed for billing and reporting (retention limit set by the administrator). |
| NFR6 | Reliability | Records shall not be lost when the system restarts (persistent database). |
| NFR7 | Accuracy | Fees shall be computed identically for identical stays (deterministic rounding rule). |
| NFR8 | Scalability | Adding slots, zones or a second lot shall need configuration, not code changes. |
| NFR9 | Accessibility | The interface shall be readable on small screens and shall show reserved slots for disabled users clearly. |
| NFR10 | Maintainability | Code and documents shall be stored in version control with a traceable history. |

## 9. User Roles and Main Use Cases

| Role | Main use cases |
|---|---|
| Driver | View free slots; filter by zone and vehicle type |
| Gate Operator | Log in; record entry; record exit and collect fee; see lot-full alerts |
| Administrator | Log in; manage slots and rates; manage users; view reports |

## 10. Acceptance Criteria (summary)

- A vehicle entry is accepted, a free slot is assigned, and the slot shows as occupied within 2 seconds.
- On exit, the correct fee is calculated and the slot returns to free.
- When no slot is free, entry is refused with a clear message.
- A user without the Administrator role cannot change rates or slots.
- Reports match the recorded entries and exits for the chosen period.
