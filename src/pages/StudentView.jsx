import { useEffect, useRef, useState } from "react";
import { MapContainer, TileLayer, Marker, Popup, useMap } from "react-leaflet";
import L from "leaflet";
import { collection, onSnapshot } from "firebase/firestore";
import { db } from "../firebase/firebase";
import "leaflet/dist/leaflet.css";
import {
  AVERAGE_BUS_SPEED_MPS,
  BUS_DETAILS,
  BUS_PARKING_LOCATION,
  COLLEGE_LOCATION,
  DEFAULT_ZOOM,
  getBusById,
} from "../config";
import { estimateMinutes, getDistanceMeters } from "../utils/geo";

// ---------- Leaflet marker icons ----------

// Builds the round white marker with an emoji inside.
function createEmojiIcon(emoji, borderClass = "border-blue-500", extraClass = "") {
  return L.divIcon({
    html: `<div class="flex items-center justify-center w-8 h-8 bg-white text-lg rounded-full border-2 ${borderClass} shadow-md ${extraClass}">${emoji}</div>`,
    className: "custom-emoji-icon",
    iconSize: [32, 32],
    iconAnchor: [16, 16],
    popupAnchor: [0, -16],
  });
}

const collegeIcon = createEmojiIcon("🏫", "border-blue-600");
const parkingIcon = createEmojiIcon("🅿️", "border-gray-400");
const selectedBusIcon = createEmojiIcon("🚌", "border-yellow-500");
const parkedBusIcon = createEmojiIcon("🚌", "border-gray-400");

// ---------- Small map helper components ----------

// Fits the map once so the college and the parking area are both visible.
function InitialBounds() {
  const map = useMap();

  useEffect(() => {
    const bounds = L.latLngBounds([COLLEGE_LOCATION, BUS_PARKING_LOCATION]);
    map.fitBounds(bounds, { padding: [40, 40] });
  }, [map]);

  return null;
}

// When the student picks a different bus, gently move the map to that bus.
// It only runs when the bus id changes, so live GPS updates do not keep
// re-centering the map every few seconds.
function FocusSelectedBus({ busId, position }) {
  const map = useMap();
  const previousBusId = useRef(busId);

  useEffect(() => {
    if (previousBusId.current !== busId) {
      map.flyTo(position, Math.max(map.getZoom(), DEFAULT_ZOOM), {
        duration: 0.8,
      });
      previousBusId.current = busId;
    }
  }, [busId, position, map]);

  return null;
}

// Firestore may store the time as an ISO string or as a Timestamp.
function formatUpdatedAt(value) {
  if (!value) return null;

  let date = null;
  if (typeof value === "string") {
    date = new Date(value);
  } else if (typeof value.toDate === "function") {
    date = value.toDate();
  }

  if (!date || Number.isNaN(date.getTime())) return null;
  return date.toLocaleTimeString();
}

export default function StudentView({ user, onSignOut }) {
  const [selectedBusId, setSelectedBusId] = useState(BUS_DETAILS[0].id);
  const [liveBuses, setLiveBuses] = useState({});
  const [liveError, setLiveError] = useState("");

  // Subscribe to the whole `buses` collection. Each bus has its own document,
  // for example buses/MALAPRABHA, so all buses stay independent.
  useEffect(() => {
    const unsubscribe = onSnapshot(
      collection(db, "buses"),
      (snapshot) => {
        const nextBuses = {};
        snapshot.forEach((busDoc) => {
          nextBuses[busDoc.id] = busDoc.data();
        });
        setLiveBuses(nextBuses);
        setLiveError("");
      },
      (error) => {
        console.error("Live bus listener error:", error);
        setLiveError(
          "Live updates are unavailable right now. Showing the parking location."
        );
      }
    );

    return () => unsubscribe();
  }, []);

  const selectedBus = getBusById(selectedBusId) || BUS_DETAILS[0];
  const selectedData = liveBuses[selectedBus.id];

  // A bus is "active" only when the document exists, is active, and has
  // valid coordinates. Otherwise it is treated as parked.
  const isBusActive = (busId) => {
    const data = liveBuses[busId];
    return Boolean(
      data &&
        data.active === true &&
        typeof data.lat === "number" &&
        typeof data.lng === "number"
    );
  };

  const getBusPosition = (busId) => {
    const data = liveBuses[busId];
    if (isBusActive(busId)) return [data.lat, data.lng];
    return BUS_PARKING_LOCATION;
  };

  const selectedPosition = getBusPosition(selectedBus.id);
  const selectedActive = isBusActive(selectedBus.id);
  const lastUpdated = formatUpdatedAt(selectedData?.updatedAt);

  // Rough straight-line ETA from the bus to the campus.
  const etaMinutes = selectedActive
    ? estimateMinutes(
        getDistanceMeters(selectedPosition, COLLEGE_LOCATION),
        AVERAGE_BUS_SPEED_MPS
      )
    : null;

  return (
    <div className="h-dvh w-full flex flex-col bg-gray-50">
      {/* Top header bar */}
      <header className="bg-blue-600 text-white px-4 py-3 flex justify-between items-center shadow-md z-30">
        <div className="min-w-0">
          <h1 className="text-base font-bold">College Bus Tracker</h1>
          <p className="text-[10px] text-blue-100 truncate">{user?.email}</p>
        </div>
        <button
          onClick={onSignOut}
          className="bg-blue-800 hover:bg-blue-900 text-xs text-white px-3 py-1.5 rounded transition"
        >
          Sign Out
        </button>
      </header>

      {/* Map and floating cards */}
      <div className="flex-1 relative w-full min-h-0 overflow-hidden">
        {/* Left sidebar: choose a bus */}
        <div className="absolute top-3 left-3 w-32 sm:w-40 bg-white/95 backdrop-blur-sm rounded-xl shadow-lg p-2.5 z-20 space-y-1 max-h-[60%] overflow-y-auto border border-gray-200">
          <h3 className="text-[10px] font-bold text-gray-500 uppercase tracking-wider text-center mb-2">
            Select Bus
          </h3>
          {BUS_DETAILS.map((bus) => {
            const active = isBusActive(bus.id);
            const selected = selectedBusId === bus.id;

            return (
              <button
                key={bus.id}
                type="button"
                onClick={() => setSelectedBusId(bus.id)}
                className={`w-full text-left p-1.5 rounded-lg text-xs transition-colors ${
                  selected
                    ? "bg-blue-100 border border-blue-400"
                    : "hover:bg-gray-100 border border-transparent"
                }`}
              >
                <span className="flex items-center gap-1.5">
                  <span
                    className={`w-1.5 h-1.5 rounded-full ${
                      active ? "bg-green-500" : "bg-gray-300"
                    }`}
                  />
                  <span className="font-semibold text-blue-700 leading-tight">
                    {bus.name.split(" (")[0]}
                  </span>
                </span>
                <span className="block text-[10px] text-gray-500 pl-3">
                  {bus.registration}
                </span>
              </button>
            );
          })}
        </div>

        {/* Selected bus info card (top right) */}
        <div className="absolute top-3 right-3 bg-white/95 backdrop-blur-sm rounded-xl shadow-lg p-3 z-20 w-36 sm:w-44 border border-blue-500 text-xs">
          <h4 className="font-bold text-blue-700 uppercase leading-tight">
            {selectedBus.name.split(" (")[0]}
          </h4>
          <p className="text-gray-700 font-medium mt-1">
            {selectedBus.driverName}
          </p>
          <p className="text-[10px] text-gray-500 mt-1">
            Route: {selectedBus.route}
          </p>
          <p className="text-[10px] text-gray-500">
            Stops: {selectedBus.stops}
          </p>
          <p className="text-[10px] text-gray-500">
            Via: {selectedBus.via.join(", ")}
          </p>
        </div>

        {/* Leaflet map */}
        <MapContainer
          center={COLLEGE_LOCATION}
          zoom={DEFAULT_ZOOM}
          style={{ height: "100%", width: "100%" }}
          zoomControl={false}
          className="z-0"
        >
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />

          <InitialBounds />
          <FocusSelectedBus
            busId={selectedBus.id}
            position={selectedPosition}
          />

          {/* College marker */}
          <Marker position={COLLEGE_LOCATION} icon={collegeIcon}>
            <Popup>
              <strong>KLE Institute of Technology</strong>
              <br />
              Opp. Airport, Hubballi
            </Popup>
          </Marker>

          {/* Parking marker */}
          <Marker position={BUS_PARKING_LOCATION} icon={parkingIcon}>
            <Popup>College Bus Parking Area</Popup>
          </Marker>

          {/* Selected bus marker */}
          <Marker
            position={selectedPosition}
            icon={selectedActive ? selectedBusIcon : parkedBusIcon}
            zIndexOffset={1000}
          >
            <Popup>
              <strong>{selectedBus.name}</strong>
              <br />
              {selectedBus.registration}
              <br />
              Status:{" "}
              {selectedActive ? "Active on Route 🟢" : "Parked 🅿️"}
              {lastUpdated && (
                <>
                  <br />
                  Updated: {lastUpdated}
                </>
              )}
            </Popup>
          </Marker>
        </MapContainer>

        {/* Bottom floating card: status and ETA */}
        <div className="absolute bottom-4 left-1/2 -translate-x-1/2 bg-white/95 backdrop-blur-sm p-3 rounded-2xl shadow-xl border border-blue-200 w-[calc(100%-1.5rem)] max-w-xs text-center z-20">
          <div className="flex items-center justify-center space-x-2 mb-1">
            <span
              className={`w-2.5 h-2.5 rounded-full ${
                selectedActive ? "bg-green-500 animate-pulse" : "bg-gray-400"
              }`}
            />
            <span className="text-xs font-bold text-gray-800">
              {selectedBus.name.split(" (")[0]}{" "}
              {selectedActive ? "is Live on Route" : "is Parked"}
            </span>
          </div>

          <div className="flex justify-around items-center mt-2 border-t pt-2 text-xs">
            <div>
              <p className="text-[10px] text-gray-500 uppercase">Status</p>
              <p className="font-semibold text-blue-600">
                {selectedActive ? "Moving" : "Stopped"}
              </p>
            </div>
            <div className="border-r h-6 border-gray-200" />
            <div>
              <p className="text-[10px] text-gray-500 uppercase">
                ETA to Campus
              </p>
              <p className="font-semibold text-blue-600">
                {etaMinutes ? `${etaMinutes} min` : "--"}
              </p>
            </div>
          </div>

          {liveError && (
            <p className="text-[10px] text-red-600 mt-2">{liveError}</p>
          )}
        </div>
      </div>
    </div>
  );
}
