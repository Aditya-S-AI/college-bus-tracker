# AI Agent Context

## Project Overview
College-bus tracking system using a dashboard. Restricted to college students/admin.

## Requirements
1. **Mobile-First:** Priority on mobile, responsive for all screens.
2. **Access Control:** Sign-in restricted to college email domain or approved list.
3. **Roles:** 
   - `student`: View bus live map + ETA.
   - `driver`: Send GPS location every few seconds.
   - `admin`: Manage buses, routes, drivers, and students; view all buses.
4. **Real-time:** Updates using Firestore.

## Tech Stack
- React + Vite + Tailwind CSS
- Leaflet + OpenStreetMap
- Firebase (Authentication + Firestore)
- Environment variables in `.env` (gitignored).

## Implementation Plan
- **Phase 1:** Scaffold project, basic Leaflet map with simulated bus movement.
- **Phase 2:** Firebase setup, Driver View (GPS upload), Security Rules (only drivers write location, only admins manage data).
- **Phase 3:** Admin Dashboard & Role-based access.
- **Phase 4:** ETA calculation and UI polish.
