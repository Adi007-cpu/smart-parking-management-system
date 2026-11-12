# Process Model and Justification

## 1. Chosen model: Incremental Development

We use the **Incremental process model** with three planned increments. Each increment delivers a usable part of the system and is planned, designed, built and checked before the next one starts. Work is tracked on a GitHub Projects Kanban board (Backlog, In Progress, Review, Done), and every task is a GitHub issue linked to commits.

## 2. Increments

| Increment | Contents | Requirements covered | Output |
|---|---|---|---|
| 1. Core | Slot data, vehicle entry and exit, slot allocation, lot-full handling, login | FR1, FR3, FR4, FR5, FR6, FR11 | A working gate flow on simulated data |
| 2. Fees and admin | Rate configuration, fee calculation and receipt, slot management, duplicate-entry check | FR7, FR8, FR9, FR12, FR14 | Complete billing and administration |
| 3. Reports and polish | Occupancy and revenue reports, filters, corrections, usability fixes | FR2, FR10, FR13 | Reporting and a presentation-ready system |

Increment 1 is the minimum useful product. If time runs short, increment 3 can be reduced without affecting the core.

## 3. Why Incremental fits this project

1. **The core is clear but the extras are uncertain.** Slots and entry/exit are well understood, while reports and extras may change as the team learns more. Incremental delivery fixes the core first and keeps the rest flexible.
2. **A working core exists early.** Even if the schedule slips, the team still has a usable, demonstrable system from increment 1.
3. **Short time and small team.** Three small increments are easier to estimate, assign and track than one large delivery, and each fits in a few days.
4. **Risk is reduced.** The riskiest items (slot allocation logic, fee calculation) are built first, so problems show up early.
5. **Easy to trim.** Lower-priority requirements (MoSCoW "Should" and "Could") sit in the last increment and can be cut without breaking the rest.

## 4. Why not the alternatives

| Model | Why it was not chosen |
|---|---|
| Waterfall | No working system until the end and no room to change requirements. Too risky for a one-month deadline. |
| Full Scrum | Needs a product owner, a team large enough for daily meetings, and several sprints for the ceremonies to pay off. Too heavy for four people and nine working days. We borrow the useful parts instead (Kanban board, short reviews, retrospective). |
| Spiral | Strong on risk analysis, but the formal risk cycles and cost are more than a small, low-risk project needs. |
| Prototyping | Useful for unclear requirements, but our requirements are already fairly clear. |

## 5. How the model is applied

- **Planning:** requirements are prioritised with MoSCoW and assigned to increments (Section 2).
- **Tracking:** one GitHub issue per deliverable, assigned to an owner with a due date; cards move across the board as work progresses.
- **Version control:** all documents and code are committed to the GitHub repository; commit messages reference the issue number (for example, `Add WBS, closes #4`).
- **Review:** each deliverable is reviewed by the lead before it moves to Done.
- **Retrospective:** a short review at the end of the project records what went well, what did not, and what to change next time.

## 6. Limitations of the model

- Increments must be planned carefully, because later increments depend on the design decisions of the earlier ones.
- Without discipline, early increments can grow and take time from later ones. This is managed by fixing the scope of each increment in advance and tracking it on the board.
