# Sequence Diagrams

## 1. Vehicle entry (including the lot-full and duplicate-entry cases)

```mermaid
sequenceDiagram
    actor GO as Gate Operator
    participant UI as Web Interface
    participant API as Backend API
    participant DB as Database
    participant DASH as Live Availability Display

    GO->>UI: Enter plate number and vehicle type
    UI->>API: POST /entries
    API->>DB: Check for an open session with this plate
    DB-->>API: Result
    alt Open session already exists
        API-->>UI: Error - vehicle already inside
        UI-->>GO: Show duplicate-entry message
    else No open session
        API->>DB: Find a free slot for this vehicle type
        DB-->>API: Free slot or none
        alt No free slot
            API-->>UI: Lot full
            UI-->>GO: Show lot-full message and refuse entry
        else Free slot found
            API->>DB: Mark slot occupied and create session
            DB-->>API: Saved
            API-->>UI: Slot assigned
            UI-->>GO: Show slot and entry ticket
            API-)DASH: Push updated slot status
        end
    end
```

## 2. Vehicle exit and fee

```mermaid
sequenceDiagram
    actor GO as Gate Operator
    participant UI as Web Interface
    participant API as Backend API
    participant DB as Database
    participant DASH as Live Availability Display

    GO->>UI: Enter plate number
    UI->>API: POST /exits
    API->>DB: Find open session and rate
    DB-->>API: Session and rate
    alt No open session
        API-->>UI: Error - no vehicle found
        UI-->>GO: Show error message
    else Session found
        API->>API: Calculate duration and fee
        API->>DB: Close session, store fee, free slot
        DB-->>API: Saved
        API-->>UI: Fee and receipt
        UI-->>GO: Show fee and receipt
        API-)DASH: Push updated slot status
    end
```

## 3. Simulated sensor feed (stands in for hardware)

```mermaid
sequenceDiagram
    participant SIM as Simulator
    participant API as Backend API
    participant DB as Database

    loop Every few seconds
        SIM->>API: POST /entries or POST /exits with generated vehicle
        API->>DB: Same processing as manual entry or exit
        DB-->>API: Saved
        API-->>SIM: Accepted
    end
```

The simulator uses the same endpoints as the gate operator interface. Replacing it with real sensors would change only the client that sends the events, not the backend.
