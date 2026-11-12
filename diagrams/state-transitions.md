# State Transition Diagrams

State transitions explained during the demo: what happens to a **parking slot** and to a **parking session** when a vehicle enters and leaves.

## 1. Parking slot states

```mermaid
stateDiagram-v2
    [*] --> Free : Admin adds slot
    Free --> Occupied : Vehicle entry allocated
    Occupied --> Free : Vehicle exit recorded
    Free --> Reserved : Admin reserves slot
    Reserved --> Free : Admin releases reservation
    Reserved --> Occupied : Authorised vehicle enters
    Free --> Disabled : Admin disables slot
    Disabled --> Free : Admin re-enables slot
    Occupied --> Disabled : Not allowed, exit first
```

| State | Meaning | Shown to drivers as |
|---|---|---|
| Free | Available for any matching vehicle | Available |
| Occupied | A vehicle with an open session is in the slot | Not available |
| Reserved | Held for a specific use, for example accessible parking | Reserved |
| Disabled | Out of service, for example for maintenance | Not available |

The last transition (Occupied to Disabled) is blocked on purpose: a slot can only be disabled when it is free.

## 2. Parking session states

```mermaid
stateDiagram-v2
    [*] --> Open : Entry recorded and slot assigned
    Open --> Closed : Exit recorded and fee calculated
    Open --> Corrected : Operator corrects a wrong entry
    Corrected --> Open : Correction saved and logged
    Closed --> [*]
```

## 3. Walk-through used in the demo

1. The slot A-12 is **Free**. The operator records a car entry. The system finds A-12 and allocates it.
2. Slot A-12 changes from **Free** to **Occupied**, and a session is created in state **Open**.
3. The live display updates within 2 seconds.
4. On exit, the system calculates the fee. The session changes from **Open** to **Closed**.
5. Slot A-12 changes from **Occupied** back to **Free** and becomes available again.
