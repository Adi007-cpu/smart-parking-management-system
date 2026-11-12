# smart-parking-management-system
# Smart Parking Management System

**Course:** Software Engineering, CCA Team Project (20 marks)
**Team:** Team 8
**Submission date:** 15 November 2026

## Purpose

This repository holds the project documentation, models and planning artifacts for a **Smart Parking Management System**. The system provides information about available parking slots and manages vehicle entry and exit, with automatic slot allocation, fee calculation and occupancy reports.

The project is a **software prototype**: slot and vehicle events come from a simulator that stands in for sensors, so no physical hardware is needed. The deliverables of this submission are the requirements, process model, project plan, design models and ethical analysis. The system itself is specified and designed, not coded.

## Team

| Name | USN | Role | Main contribution |
|---|---|---|---|
| Aditya | 1TD24AI011 | Project lead | Repository and board, requirements, process model, WBS and Gantt, DFDs, sequence and architecture diagrams, report |
| Surabhi | 1TD24AI156 | Team member | Risk list |
| Ashika | 1TD24AI031 | Team member | Ethics table and professional responsibilities |
| Aishani | 1TD24AI015 | Team member | System functions list |

Each member also prepares and presents their own slides.

## Tools used

| Purpose | Tool |
|---|---|
| Version control and repository | Git and GitHub |
| Task board, owners, status, milestones | GitHub Issues, Milestones and GitHub Projects (Kanban board) |
| Schedule and effort estimates | Google Sheets / Excel (`wbs-gantt.xlsx`) |
| Diagrams | Mermaid (rendered on GitHub), draw.io |
| Documentation and report | Markdown, Google Docs, PDF export |
| Presentation | Google Slides / PowerPoint |

## Repository structure

| Folder | Contents |
|---|---|
| `/requirements` | Requirements and scope document, system functions list |
| `/planning` | Process model and diagram, WBS, estimates and Gantt chart, risk list |
| `/diagrams` | DFD Levels 0, 1 and 2, data dictionary, sequence diagrams, state transitions, architecture diagram |
| `/report` | Ethics table and professional responsibilities, final report |
| `/presentation` | Slides |

## How to view the project

No installation is needed, because everything is documentation.

1. Open a folder on GitHub and click a `.md` file. Diagrams written in Mermaid are drawn automatically in the browser.
2. Open `planning/wbs-gantt.xlsx` in Excel or Google Sheets to see the WBS, owners, effort estimates and Gantt chart.
3. Open the **Issues** tab and the **Projects** board to see tasks, owners, status and milestones.
4. Open the **Commits** history to see the work of each member.

## Process model

**Incremental development** with three increments (core, fees and administration, reports and polish). The justification and the process model diagram are in `/planning`.

## Planned technology stack (for the prototype design)

React (frontend), FastAPI (backend), PostgreSQL (database), WebSocket for live slot updates, hosted on Vercel and Render. Reasons and limitations are in `diagrams/architecture.md`.

## Project management approach

- One GitHub issue per deliverable, with an owner and due date
- Board columns: Backlog, In Progress, Review, Done
- Commit messages refer to the issue number, for example `Add WBS, closes #6`
- Lead reviews each deliverable before it moves to Done

## Ethical notes

The system handles vehicle plate numbers, which are personal data. The team limits what is stored, limits how long it is kept, restricts access by role and avoids publishing any real personal data. The full issue-and-mitigation table is in `/report`. All tools and libraries used are open source or free-tier services and are acknowledged here.

## Acknowledgements

Course: Software Engineering, instructor-provided CCA guidelines. Diagrams use the open-source Mermaid library built into GitHub.

## Licence

Academic coursework. Not for commercial use.
