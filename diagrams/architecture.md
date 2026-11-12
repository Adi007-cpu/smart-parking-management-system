# System Architecture and Deployment

## 1. Architectural style

A **three-tier architecture** (presentation, application, data) with a separate **simulator** as an event source. The tiers are loosely coupled through a REST API, with a WebSocket channel for live slot updates.

```mermaid
flowchart TB
    subgraph Clients
        OP[Gate Operator Interface]
        AD[Admin Dashboard]
        DR[Driver Availability Display]
        SIM[Simulator - stands in for sensors]
    end

    subgraph Application Tier
        API[REST API<br/>entries, exits, slots, rates, reports]
        AUTH[Authentication and role checks]
        FEE[Allocation and fee logic]
        WS[WebSocket broadcaster<br/>live slot status]
    end

    subgraph Data Tier
        DB[("Relational database<br/>Slots, Sessions, Users, Rates")]
    end

    OP --> API
    AD --> API
    SIM --> API
    DR --> WS
    API --> AUTH
    API --> FEE
    FEE --> DB
    AUTH --> DB
    API --> WS
```

## 2. Components

| Component | Responsibility |
|---|---|
| Web interface (React) | Gate operator screen, admin dashboard, public availability display |
| REST API (FastAPI, Python) | Entry, exit, slot, rate and report endpoints; validation |
| Authentication | Login, hashed passwords, role checks for Administrator and Gate Operator |
| Allocation and fee logic | Finds a free slot for the vehicle type, calculates duration and fee |
| WebSocket broadcaster | Pushes slot status changes to open displays within 2 seconds |
| Database (PostgreSQL) | Persistent storage for slots, sessions, users and rates |
| Simulator (Python script) | Generates realistic entry and exit events through the same API |

## 3. Deployment view

```mermaid
flowchart LR
    U[User browser] -->|HTTPS| FE[Frontend host<br/>static React build]
    FE -->|HTTPS REST and WebSocket| BE[Backend host<br/>FastAPI service]
    SIM[Simulator process] -->|HTTPS| BE
    BE -->|SQL over TLS| DB[(Managed PostgreSQL)]
```

| Layer | Planned hosting | Notes |
|---|---|---|
| Frontend | Static hosting (Vercel) | Free tier, deployed from the GitHub repository |
| Backend | Web service (Render) | Free tier, deployed from the GitHub repository |
| Database | Managed PostgreSQL | Free tier, daily backup if available |
| Simulator | Runs beside the backend or on a developer machine | Configurable event rate |

This is the planned deployment for the prototype. Hardware sensors are out of scope; the simulator is the single swap point where real sensors or cameras would connect.

## 4. Quality attributes and how the design supports them

| Attribute | Design decision |
|---|---|
| Performance | Live updates pushed over WebSocket rather than polled; indexed slot status column |
| Security | HTTPS, hashed passwords, role checks on every staff endpoint, plate data retention limit |
| Reliability | All state in the database, none in server memory |
| Scalability | Stateless API can be run as more instances; zones and slots are configuration data |
| Maintainability | Layered code, one repository, issue-linked commits |

## 5. Bottlenecks and risks

| Bottleneck | Impact | Mitigation |
|---|---|---|
| Two vehicles allocated the same slot at the same moment | Double allocation | Allocate inside a database transaction with a row lock on the slot |
| Many displays connected to one WebSocket service | Slower updates at peak | Broadcast only status changes, not full lists; scale the API horizontally |
| Free-tier hosts sleep when idle | Slow first request in a demo | Warm up the service before the presentation |
| Single database | Single point of failure and a load limit | Backups; read replica if the system grows |
| Simulator rate too high | Unrealistic load, noisy demo | Configurable rate with a safe default |

## 6. Technology choices and rationale

| Choice | Reason |
|---|---|
| FastAPI | Quick to build, built-in validation and WebSocket support |
| React + Vite | Component-based, fast to build dashboards |
| PostgreSQL | Transactions and row locking needed for safe slot allocation |
| GitHub | Required by the course; also used for the board and issue-linked commits |
