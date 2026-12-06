# KLEIT College Bus Tracker

A mobile-first web app that lets students of **KLE Institute of Technology, Hubballi** see
where their college bus is on a live map, while the driver's phone sends the bus GPS location
in real time. Admin tools for managing buses are planned in Phase 3.

Mini-project title: **College-bus tracking system using dashboard**.

## Features

### Student view (working)
- Secure sign-in with a college email (`@kleit.ac.in`).
- Pick a bus from the sidebar (5 college buses).
- Live map with the selected bus, the college, and the parking area.
- Live status (moving/parked), last update time, and a rough ETA to campus.

### Driver view (working)
- The driver selects their bus.
- Big **Start Trip / Stop Trip** buttons.
- The phone GPS (`navigator.geolocation.watchPosition`) is sent to Firestore at most every
  3 seconds.
- **Stop Trip** parks the bus at the campus parking location.
- Clear messages for denied permission, no signal, and timeouts.

### Admin view (Phase 3)
- Currently a placeholder screen. Phase 3 will add CRUD for buses, routes, drivers and
  students, plus a map showing all active buses.

### Security
- Firestore rules (`firestore.rules`) allow:
  - reads only for signed-in college users,
  - bus writes only for users whose role is `driver` or `admin`,
  - users to read/create their own profile but not change their own role,
  - only admins to manage other users and delete buses.

## Tech stack
| Part | Tool |
| --- | --- |
| UI | React 19 + Vite (JavaScript/JSX) |
| Styling | Tailwind CSS v4 (`@tailwindcss/vite`) |
| Maps | Leaflet + react-leaflet + OpenStreetMap tiles |
| Login + live data | Firebase Authentication + Cloud Firestore |
| Config | `.env` with `VITE_` variables (never committed) |

## How it works

1. `src/App.jsx` listens to Firebase Auth. After sign-in it reads the user's role from
   `users/{uid}` and shows the matching page.
2. Drivers write `buses/{busId}` documents, for example `buses/MALAPRABHA`:
   ```js
   { lat, lng, active: true, updatedAt, driverUid, busName, registration }
   ```
3. `StudentView` listens to the whole `buses` collection with `onSnapshot`. Only the bus ids
   listed in `src/config.js` are shown. A bus with `active: false` (or no document) appears
   at the parking location.
4. Bus ids in `src/config.js` **are** the Firestore document ids. Keep them unique.

## Getting started

### 1. Requirements
- Node.js 20.19+ (or 22.12+) and npm
- A Firebase project (free Spark plan)

### 2. Install
Open a terminal in this folder and run:
```cmd
npm install
```

### 3. Create your `.env`
Copy `.env.example` to `.env` and fill in the values from
**Firebase Console -> Project settings -> Your apps -> Web app config**:
```
VITE_FIREBASE_API_KEY=...
VITE_FIREBASE_AUTH_DOMAIN=...
VITE_FIREBASE_PROJECT_ID=...
VITE_FIREBASE_STORAGE_BUCKET=...
VITE_FIREBASE_MESSAGING_SENDER_ID=...
VITE_FIREBASE_APP_ID=...
VITE_ALLOWED_EMAIL_DOMAIN=kleit.ac.in
```
`.env` is gitignored. Never commit it.

### 4. Firebase console setup
1. **Authentication -> Sign-in method**: enable **Email/Password**.
2. **Firestore Database**: create the database.
3. **Firestore -> Rules**: paste the contents of `firestore.rules` and publish.
4. Create your own account in the app, then open **Firestore -> users -> your uid** and
   change `role` to `driver` or `admin` to test those pages.

### 5. Run
```cmd
npm run dev
```
Open the URL printed in the terminal (usually http://localhost:5173).

### 6. Build / lint checks
```cmd
npm run build
npm run lint
```

## Testing tips
- Browsers allow GPS on `http://localhost`. To test on a real phone you need HTTPS
  (Phase 4 will deploy to Firebase Hosting).
- To test driver and student at the same time: use two browser profiles, or a
  normal window plus an incognito window.
- The old `buses/bus1` document from Phase 1 is ignored and can be deleted in the console.

## Project structure
```
college-bus-tracker/
├── firestore.rules          # Firestore security rules (paste into console)
├── src/
│   ├── App.jsx              # auth listener + role-based pages
│   ├── config.js            # coordinates, speed, 5 buses
│   ├── firebase/
│   │   └── firebase.js      # Firebase app, auth, db
│   ├── pages/
│   │   ├── Login.jsx        # email/password + college domain check
│   │   ├── StudentView.jsx  # live map
│   │   ├── DriverView.jsx   # GPS sender
│   │   └── AdminView.jsx    # Phase 3 placeholder
│   ├── utils/
│   │   └── geo.js           # haversine distance + ETA helper
│   ├── index.css            # Tailwind v4 import
│   └── main.jsx             # React entry (StrictMode)
├── .env.example             # safe template (no real keys)
└── vite.config.js
```

## Roadmap
- **Phase 1 (done):** scaffold, Tailwind v4, map with campus/parking markers.
- **Phase 2 (done):** Firebase login, roles, driver GPS, student live map, security rules.
- **Phase 3 (next):** admin dashboard (CRUD + all-buses map).
- **Phase 4:** real ETA from measured speed, UI polish, GPS failure handling, Firebase
  Hosting deployment, final report.

## Notes
- Campus coordinates were verified with OpenStreetMap Nominatim
  (`15.3509158, 75.0822104`). Do not replace them from memory.
- Firebase web config keys are not highly secret, but they still live in `.env` to keep the
  repository clean.
