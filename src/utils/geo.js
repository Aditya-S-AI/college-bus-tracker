// Small geography helpers used by the map pages.

// Haversine formula: distance between two [lat, lng] points in meters.
// We use it because GPS degrees do not map directly to meters.
export function getDistanceMeters(pointA, pointB) {
  const EARTH_RADIUS_M = 6371000;

  const lat1 = (pointA[0] * Math.PI) / 180;
  const lat2 = (pointB[0] * Math.PI) / 180;
  const dLat = ((pointB[0] - pointA[0]) * Math.PI) / 180;
  const dLng = ((pointB[1] - pointA[1]) * Math.PI) / 180;

  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos(lat1) * Math.cos(lat2) * Math.sin(dLng / 2) * Math.sin(dLng / 2);

  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  return EARTH_RADIUS_M * c;
}

// Rough ETA in whole minutes for a straight-line distance.
// Returns null when the distance is not usable (for example, parked bus).
export function estimateMinutes(distanceMeters, speedMetersPerSecond) {
  if (!Number.isFinite(distanceMeters) || distanceMeters <= 0) return null;
  if (!Number.isFinite(speedMetersPerSecond) || speedMetersPerSecond <= 0) {
    return null;
  }

  // At least 1 minute so a bus very close to campus does not show "0 min".
  return Math.max(1, Math.round(distanceMeters / speedMetersPerSecond / 60));
}
