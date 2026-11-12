Problem: Drivers waste time looking for free slots, and manual entry/exit logs are error-prone and give no live view of occupancy.
Stakeholders: drivers, gate operators, admin/parking manager, institution management.
Scope: In: live slot availability, entry/exit logging, fee calculation, admin slot and rate setup, occupancy reports, role-based login. Out: real sensor hardware (simulated data), payment gateway integration.
Functional:
FR1: view available slots
FR2: register vehicle entry and allocate a slot
FR3: register exit and calculate the fee
FR4: admin manages slots and rates
FR5: occupancy reports
FR6: login with roles
FR7: handle “lot full” and reserved slots
Non-functional: slot status updates within about 2 seconds, role-based access and encrypted data, easy for a gate operator to use, plate data retention limit, ability to add more lots.
