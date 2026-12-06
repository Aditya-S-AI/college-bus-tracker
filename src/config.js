// Verified OpenStreetMap coordinates for KLE Institute of Technology, Hubballi
export const COLLEGE_LOCATION = [15.3509158, 75.0822104];

// Designated campus parking spot near the entrance
export const BUS_PARKING_LOCATION = [15.353821532292066, 75.08258917412434];

// Default map zoom level (used before the map fits its bounds)
export const DEFAULT_ZOOM = 17;

// Average city-bus speed used only for the rough ETA estimate (~25 km/h).
// Phase 4 will replace this with a speed measured from real GPS updates.
export const AVERAGE_BUS_SPEED_MPS = 7;

// College bus details.
// IMPORTANT: each bus `id` is also its Firestore document id under `buses/`,
// for example buses/MALAPRABHA. DriverView writes to buses/<the driver's bus>.
export const BUS_DETAILS = [
  {
    id: 'MALAPRABHA',
    name: 'MALAPRABHA (ಮಲಪ್ರಭಾ)',
    driverName: 'Sangappa kittur',
    registration: 'KA 63 A6099',
    route: 'KLE - BVB',
    stops: 10,
    via: ['Akshay Park', 'Thollankari', 'Sidheshwar Park', 'Arts college'],
    experience: '19 years'
  },
  {
    id: 'SHALMALA',
    name: 'SHALMALA (ಶಾಲ್ಮಲಾ)',
    driverName: 'Mohammad nadaf',
    registration: 'KA 25 DA3010',
    route: 'KLE - Dharwad',
    stops: 8,
    via: ['hubli-dharwad Bypass', 'Nugikari', 'SDM', 'Thejasvi nagar']
  },
  {
    id: 'MARKANDEYYA',
    name: 'MARKANDEYYA (ಮಾರ್ಕಂಡೇಯ)',
    driverName: 'renukappa',
    registration: 'KA 25 D9701',
    route: 'KLE - goppankoppa',
    stops: 12,
    via: ['Hosur cross']
  },
  {
    id: 'BHEEMA',
    name: 'BHEEMA (ಭೀಮ)',
    driverName: 'Shakar Yekundi',
    registration: 'KA 63 A6096',
    route: 'KLE - Madhura Colony',
    stops: 8,
    via: ['Hosur Cross', 'Railway Station', 'Keshapur']
  },
  {
    id: 'MAHADAYYI',
    name: 'MAHADAYYI (ಮಹದಾಯಿ)',
    driverName: 'Shivappa katti',
    registration: 'KA 25 D9701',
    route: 'KLE - Endipump',
    stops: 8,
    via: ['Akshay Park', 'R N Shetty Road']
  }
];

// Small helper so pages can look a bus up by id.
export function getBusById(busId) {
  return BUS_DETAILS.find((bus) => bus.id === busId) || null;
}
