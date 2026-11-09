// Test coordinates for KLE Institute of Technology, Hubli
// These should be replaced with actual bus route GPS coordinates later.
export const COLLEGE_LOCATION = [15.3509158, 75.0822104];
export const BUS_PARKING_LOCATION = [15.353821532292066, 75.08258917412434]; // where the college bus parks
export const DEFAULT_ZOOM = 17;
export const BUS_SPEED_MPS = 6; // simulation only
// Keep false until real GPS data from the college bus is connected (Phase 2).
export const SIMULATE_BUS = false; // set to false to keep the bus parked at BUS_PARKING_LOCATION
export const DEBUG_CLICK_COORDS = false;
export const SIMULATED_ROUTE = [
    BUS_PARKING_LOCATION,
    COLLEGE_LOCATION
];
