import { useEffect, useRef, useState } from "react";
import { doc, setDoc } from "firebase/firestore";
import { db } from "../firebase/firebase";
import { BUS_DETAILS, BUS_PARKING_LOCATION, getBusById } from "../config";

// Send a new position to Firestore at most once every 3 seconds.
const WRITE_INTERVAL_MS = 3000;

const GEO_OPTIONS = {
  enableHighAccuracy: true,
  maximumAge: 1000,
  timeout: 10000,
};

export default function DriverView({ user, onSignOut }) {
  const [selectedBusId, setSelectedBusId] = useState(BUS_DETAILS[0].id);
  const [isTracking, setIsTracking] = useState(false);
  const [currentPos, setCurrentPos] = useState(null);
  const [errorMsg, setErrorMsg] = useState("");
  const [lastUpdated, setLastUpdated] = useState(null);

  // The watcher id and last-write time live in refs so that changing them
  // does not re-render the page or restart the GPS watcher.
  const watchIdRef = useRef(null);
  const lastWriteRef = useRef(0);

  const selectedBus = getBusById(selectedBusId) || BUS_DETAILS[0];

  // Always stop the GPS watcher when the page is closed/unmounted.
  useEffect(() => {
    return () => {
      if (watchIdRef.current !== null) {
        navigator.geolocation.clearWatch(watchIdRef.current);
        watchIdRef.current = null;
      }
    };
  }, []);

  // Write one bus document (buses/<busId>) to Firestore.
  const publishPosition = async (lat, lng, active) => {
    await setDoc(doc(db, "buses", selectedBus.id), {
      lat,
      lng,
      active,
      busName: selectedBus.name,
      registration: selectedBus.registration,
      driverUid: user.uid,
      updatedAt: new Date().toISOString(),
    });
    setLastUpdated(new Date().toLocaleTimeString());
  };

  const startTrip = () => {
    setErrorMsg("");

    if (!navigator.geolocation) {
      setErrorMsg("Geolocation is not supported by this browser.");
      return;
    }

    if (watchIdRef.current !== null) return;

    lastWriteRef.current = 0;

    const id = navigator.geolocation.watchPosition(
      (position) => {
        const { latitude, longitude } = position.coords;
        setCurrentPos([latitude, longitude]);

        // Throttle Firestore writes so we do not spam the database.
        const now = Date.now();
        if (now - lastWriteRef.current < WRITE_INTERVAL_MS) return;
        lastWriteRef.current = now;

        publishPosition(latitude, longitude, true).catch((err) => {
          setErrorMsg("Could not send location: " + err.message);
        });
      },
      (err) => {
        if (err.code === err.PERMISSION_DENIED) {
          // Permission will not recover on its own, so stop tracking.
          if (watchIdRef.current !== null) {
            navigator.geolocation.clearWatch(watchIdRef.current);
            watchIdRef.current = null;
          }
          setIsTracking(false);
          setErrorMsg(
            "Location permission denied. Allow location access in your browser settings and try again."
          );
        } else if (err.code === err.POSITION_UNAVAILABLE) {
          setErrorMsg("Your location is unavailable. Move near a window or outdoors.");
        } else if (err.code === err.TIMEOUT) {
          setErrorMsg("GPS timed out. Please try again.");
        } else {
          setErrorMsg(`GPS error (${err.code}): ${err.message}`);
        }
      },
      GEO_OPTIONS
    );

    watchIdRef.current = id;
    setIsTracking(true);
  };

  const stopTrip = async () => {
    if (watchIdRef.current !== null) {
      navigator.geolocation.clearWatch(watchIdRef.current);
      watchIdRef.current = null;
    }

    setIsTracking(false);
    setCurrentPos(null);

    try {
      await publishPosition(
        BUS_PARKING_LOCATION[0],
        BUS_PARKING_LOCATION[1],
        false
      );
    } catch (err) {
      setErrorMsg("Failed to reset the bus status: " + err.message);
    }
  };

  // A driver can change the bus only while not on a trip.
  const handleBusChange = (event) => {
    if (isTracking) return;
    setSelectedBusId(event.target.value);
    setCurrentPos(null);
    setLastUpdated(null);
    setErrorMsg("");
  };

  // If the driver signs out mid-trip, park the bus first so students do not
  // keep seeing a frozen "active" bus that is not moving.
  const handleSignOut = async () => {
    if (isTracking) {
      await stopTrip();
    }
    onSignOut();
  };

  return (
    <div className="min-h-dvh bg-gray-100 flex flex-col p-4">
      {/* Driver header */}
      <header className="bg-blue-600 text-white p-3 rounded-lg shadow flex justify-between items-center mb-4">
        <div className="min-w-0">
          <h1 className="font-bold text-sm">Driver Dashboard</h1>
          <p className="text-xs text-blue-100 truncate">{user?.email}</p>
        </div>
        <button
          onClick={handleSignOut}
          className="bg-blue-800 hover:bg-blue-900 text-xs text-white px-3 py-1.5 rounded"
        >
          Sign Out
        </button>
      </header>

      {/* Controls card */}
      <div className="bg-white rounded-lg shadow-md p-6 flex-1 flex flex-col justify-between max-w-md mx-auto w-full">
        <div>
          <h2 className="text-base font-bold text-gray-800 mb-3">
            Select Your Bus
          </h2>

          <label className="block text-xs font-semibold text-gray-600 mb-1">
            Bus
          </label>
          <select
            value={selectedBusId}
            onChange={handleBusChange}
            disabled={isTracking}
            className="w-full px-3 py-2 text-sm border rounded-lg bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:bg-gray-100 disabled:text-gray-500"
          >
            {BUS_DETAILS.map((bus) => (
              <option key={bus.id} value={bus.id}>
                {bus.name} - {bus.registration}
              </option>
            ))}
          </select>

          <p className="text-[11px] text-gray-500 mt-2">
            Route: {selectedBus.route} • {selectedBus.stops} stops
          </p>

          <div className="flex items-center space-x-2 mt-4 mb-3">
            <span
              className={`inline-block w-3 h-3 rounded-full ${
                isTracking ? "bg-green-500 animate-pulse" : "bg-gray-400"
              }`}
            />
            <span className="text-sm font-medium text-gray-700">
              {isTracking
                ? "Trip Active (Sending GPS)"
                : "Trip Stopped (Parked)"}
            </span>
          </div>

          {errorMsg && (
            <div className="bg-red-50 text-red-600 p-3 text-xs rounded mb-4 border border-red-200">
              {errorMsg}
            </div>
          )}

          {currentPos && (
            <div className="bg-gray-50 p-3 rounded border text-xs text-gray-600 space-y-1 mb-4">
              <div>
                Latitude:{" "}
                <span className="font-mono">{currentPos[0].toFixed(6)}</span>
              </div>
              <div>
                Longitude:{" "}
                <span className="font-mono">{currentPos[1].toFixed(6)}</span>
              </div>
              {lastUpdated && <div>Last Sent: {lastUpdated}</div>}
            </div>
          )}
        </div>

        {/* Big mobile-friendly action buttons */}
        <div className="space-y-3 pt-4">
          {!isTracking ? (
            <button
              onClick={startTrip}
              className="w-full bg-green-600 hover:bg-green-700 text-white font-bold py-4 rounded-xl text-lg shadow-lg active:scale-95 transition"
            >
              Start Trip 🚌
            </button>
          ) : (
            <button
              onClick={stopTrip}
              className="w-full bg-red-600 hover:bg-red-700 text-white font-bold py-4 rounded-xl text-lg shadow-lg active:scale-95 transition"
            >
              Stop Trip ⏹️
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
