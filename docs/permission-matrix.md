# Permission Matrix

This document defines role-based access permissions for major
API endpoints and application features.

## Roles
- ADMIN
- DOCTOR
- STAFF
- PATIENT

---

## API Endpoints

| Endpoint | Description | Allowed Roles |
|--------|------------|---------------|
| POST /auth/login | User login | ADMIN, DOCTOR, STAFF, PATIENT |
| GET /users | List users | ADMIN |
| POST /users | Create user | ADMIN |
| GET /users/{id} | View user profile | ADMIN, STAFF |
| PUT /users/{id} | Update user | ADMIN |
| DELETE /users/{id} | Delete user | ADMIN |
| GET /patients | List patients | ADMIN, DOCTOR, STAFF |
| GET /patients/{id} | View patient record | ADMIN, DOCTOR |
| POST /appointments | Create appointment | ADMIN, STAFF |
| GET /appointments | View appointments | ADMIN, DOCTOR, STAFF |
| PUT /appointments/{id} | Update appointment | ADMIN, DOCTOR |
| DELETE /appointments/{id} | Cancel appointment | ADMIN |

---

## Frontend Features

| Feature | Description | Allowed Roles |
|-------|------------|---------------|
| Admin Dashboard | System administration | ADMIN |
| Doctor Dashboard | Patient management | DOCTOR |
| Staff Dashboard | Scheduling & support | STAFF |
| Patient Portal | View profile & appointments | PATIENT |
| User Management UI | Create/update users | ADMIN |
| Appointment Management | Manage appointments | ADMIN, DOCTOR, STAFF |

---

## Notes
- Backend enforces permissions via JWT and role-based dependencies.
- Frontend hides unauthorized routes and UI elements.
- This matrix should be updated when new endpoints or roles are added.
