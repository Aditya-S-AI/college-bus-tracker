# AI Agent Context

> Keep this file updated at the end of every work session so any agent can continue safely.

## Project Overview
"College-bus tracking system using dashboard" - a mini-project for KLE Institute of Technology,
Opp. Airport, Hubballi-580027, Karnataka. A mobile-first React website where verified college
users track college buses live on a map. Built by a 3rd-year engineering student (beginner),
so keep code simple, commented, and explain changes in plain words.

## Current Status
- **Phase 1: DONE** - Vite + React + Tailwind v4 scaffold, Leaflet map, layout.
- **Phase 2: DONE** - Firebase Auth (Email/Password), college-domain restriction, role-based
  routing, driver GPS broadcasting, student live map, Firestore security rules.
- **Phase 3: NEXT** - real Admin dashboard: CRUD for buses/drivers/students/routes and one map
  showing all buses. `AdminView.jsx` is still a placeholder.
- **Phase 4: LATER** - better ETA (speed measured from GPS), final UI polish, Firebase Hosting.

## Requirements
1. Mobile-first, then tablet/laptop/desktop.
2. Sign-in restricted to the college email domain (`@kleit.ac.in`) or an admin-approved list.
3. Roles:
   - `student`: view live bus map + ETA.
   - `driver`: send GPS location every few seconds.
   - `admin`: manage buses, routes, drivers, students; view all buses.
4. Real-time updates through Firestore.

## Tech Stack
- React 19 + Vite (JavaScript/JSX, not TypeScript)
- Tailwind CSS v4 through the `@tailwindcss/vite` plugin
- Leaflet + react-leaflet with OpenStreetMap tiles (no paid map API)
- Firebase Authentication (Email/Password) + Cloud Firestore
- Env variables in `.env` with the `VITE_` prefix (gitignored)

## Data Model (important invariants)
- `users/{uid}` = `{ email, role: "student" | "driver" | "admin", createdAt }`
  New sign-ups are always `student`; roles are promoted manually in the Firebase console
  (or later via the admin dashboard).
- `buses/{busId}` = `{ lat, lng, active, updatedAt, driverUid, busName, registration }`
  **`busId` is the bus `id` from `src/config.js`** (e.g. `MALAPRABHA`), not `bus1`.
  The old `buses/bus1` document is no longer used and may be deleted.
- `src/config.js` is the single source of truth for campus coordinates, parking location,
  average ETA speed, and `BUS_DETAILS` (5 buses).
- `firestore.rules` is the committed copy of the deployed rules. After changing rules, the
  student must paste them into Firebase Console -> Firestore -> Rules (or deploy with the CLI).

## Key Files
- `src/App.jsx` - listens to `onAuthStateChanged`, loads the role, renders Login/Student/Driver/Admin.
- `src/pages/Login.jsx` - email/password sign-in/sign-up, enforces the college domain.
- `src/pages/StudentView.jsx` - sidebar bus picker, live Firestore listener on the `buses`
  collection, selected-bus marker, parking/college markers, status + rough ETA card.
- `src/pages/DriverView.jsx` - bus selector, `watchPosition` GPS, throttled writes every 3 s.
- `src/pages/AdminView.jsx` - placeholder for Phase 3.
- `src/firebase/firebase.js` - initializes the Firebase app, exports `auth` and `db`.
- `src/utils/geo.js` - haversine distance + simple ETA helper.
- `src/config.js` - coordinates, speed, bus list.
- `firestore.rules` - security rules (college domain, roles, buses read/write).

## Commands (Windows PowerShell; CMD also works without the PowerShell notes)
- `npm install` - install dependencies.
- `npm run dev` - start the dev server (http://localhost:5173).
- `npm run build` - production build check.
- `npm run lint` - oxlint.

## Conventions and Rules
- One phase at a time. Explain new files in simple words, give run/test steps, then stop.
- Do not commit unless the student asks. Never log, print, or commit secrets.
- No simulation in the final product; the bus moves only from real driver GPS.
- Use `h-dvh` / `min-h-dvh` (not `h-screen`) for mobile browser address bars.
- Keep the Firestore listener cleanup on unmount; the app runs in React `StrictMode`.
- Keep `README.md` and this file current after every phase.

## Pitfalls Already Solved (do not repeat)
- Tailwind v4 has no `init` command and needs no `tailwind.config.js`; use `@import "tailwindcss";`
  and the Vite plugin.
- PowerShell has no `mkdir -p`; use `New-Item -ItemType Directory`.
- Use `;` instead of `&&` in Windows PowerShell 5.1.
- The map must use the verified OSM coordinates (15.3509158, 75.0822104); other coordinates
  from memory/Wikipedia were wrong.
- Firebase auth requires Email/Password enabled in the console, and the API key in `.env`
  is case-sensitive.
