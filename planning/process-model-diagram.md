# Process Model Diagram: Incremental Development

Overall flow: the project starts with one common planning phase. Each of the three increments then goes through its own analysis, design, build and test cycle and ends with a working delivery. Later increments add to the earlier ones.

```mermaid
flowchart LR
    START([Start]) --> PLAN["Common phase<br/>Problem statement, scope,<br/>requirements, plan"]

    PLAN --> I1
    subgraph I1 ["Increment 1: Core"]
        direction LR
        A1[Analyse] --> D1[Design] --> B1[Build] --> T1[Test]
    end
    I1 --> R1{{"Delivery 1<br/>Entry, exit,<br/>slot allocation, login"}}

    R1 --> I2
    subgraph I2 ["Increment 2: Fees and admin"]
        direction LR
        A2[Analyse] --> D2[Design] --> B2[Build] --> T2[Test]
    end
    I2 --> R2{{"Delivery 2<br/>Fees, rates,<br/>slot management"}}

    R2 --> I3
    subgraph I3 ["Increment 3: Reports and polish"]
        direction LR
        A3[Analyse] --> D3[Design] --> B3[Build] --> T3[Test]
    end
    I3 --> R3{{"Delivery 3<br/>Reports, filters,<br/>corrections"}}

    R3 --> END([Final system and project review])
    R1 -. "Feedback and review" .-> PLAN
    R2 -. "Feedback and review" .-> PLAN
```

## Reading the diagram

- **Common phase:** done once. Gives the requirements list, the plan and the design baseline.
- **Each increment:** a small waterfall of analyse, design, build and test, covering only the requirements assigned to it (see `process-model.md`).
- **Deliveries:** after each increment there is a working system that can be shown and reviewed.
- **Feedback arrows:** review after each delivery can change the plan for the remaining increments.

## Mapping to the project calendar

| Phase | Planned dates | Board status |
|---|---|---|
| Common phase (scope, requirements, plan) | 6 to 13 Nov | Done |
| Increment 1 design (DFD, sequence, architecture) | 12 to 13 Nov | Done |
| Report, slides, review | 13 to 14 Nov | In progress |
| Submission and demo | 15 Nov | Pending |

This is a documentation-and-design project, so each increment is carried through to its design models. Building the software itself is out of scope for this submission.
