# Frontend Role-Based Route Guards

This frontend uses React Context and a ProtectedRoute component
to enforce role-based access control.

## Role Context
The AuthContext stores the current logged-in user and their role
(e.g., ADMIN, DOCTOR, STAFF, PATIENT).

## ProtectedRoute Usage

Example of protecting an admin-only page:

```jsx
<ProtectedRoute allowedRoles={["ADMIN"]}>
  <AdminDashboard />
</ProtectedRoute>
