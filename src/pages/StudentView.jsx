import React, { useState, useEffect, useRef } from 'react';
import { MapContainer, TileLayer, Marker, Popup, useMapEvents, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import { COLLEGE_LOCATION, BUS_PARKING_LOCATION, DEFAULT_ZOOM, SIMULATED_ROUTE, BUS_SPEED_MPS, DEBUG_CLICK_COORDS, SIMULATE_BUS } from '../config';

const createEmojiIcon = (emoji) => {
    return L.divIcon({
        html: `<div style="
            background: white; 
            border: 2px solid #3b82f6; 
            border-radius: 50%; 
            width: 30px; 
            height: 30px; 
            display: flex; 
            align-items: center; 
            justify-content: center; 
            font-size: 20px; 
            box-shadow: 0 2px 5px rgba(0,0,0,0.3);
        ">${emoji}</div>`,
        className: 'custom-emoji-icon',
        iconSize: [30, 30],
        iconAnchor: [15, 15],
    });
};

const busIcon = createEmojiIcon('🚌');
const collegeIcon = createEmojiIcon('🏫');
const parkingIcon = createEmojiIcon('🅿️');
const debugIcon = createEmojiIcon('📍');

const getDistance = (p1, p2) => {
    const R = 6371000; 
    const dLat = (p2[0] - p1[0]) * Math.PI / 180;
    const dLon = (p2[1] - p1[1]) * Math.PI / 180;
    const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
              Math.cos(p1[0] * Math.PI / 180) * Math.cos(p2[0] * Math.PI / 180) * 
              Math.sin(dLon/2) * Math.sin(dLon/2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
    return R * c;
};

const MapClickHandler = ({ onMapClick }) => {
    useMapEvents({
        click(e) {
            onMapClick(e.latlng);
        },
    });
    return null;
};

const MapBoundsSetter = () => {
    const map = useMap();
    useEffect(() => {
        const bounds = L.latLngBounds([COLLEGE_LOCATION, BUS_PARKING_LOCATION]);
        map.fitBounds(bounds, { padding: [50, 50] });
    }, [map]);
    return null;
};

const StudentView = () => {
    const [busPos, setBusPos] = useState(BUS_PARKING_LOCATION);
    const [clickedMarkers, setClickedMarkers] = useState([]);
    
    const posRef = useRef({
        index: 0,
        distanceAlongSegment: 0,
        direction: 1,
        lastTime: 0
    });

    useEffect(() => {
        if (!SIMULATE_BUS) return;

        let animationFrameId;
        const animate = (time) => {
            if (!posRef.current.lastTime) posRef.current.lastTime = time;
            const deltaSeconds = (time - posRef.current.lastTime) / 1000;
            posRef.current.lastTime = time;

            const state = posRef.current;
            const route = SIMULATED_ROUTE;
            
            let currentPoint = route[state.index];
            let nextIndex = state.index + state.direction;

            if (nextIndex < 0 || nextIndex >= route.length) {
                state.direction *= -1;
                nextIndex = state.index + state.direction;
            }

            const nextPoint = route[nextIndex];
            const segmentLength = getDistance(currentPoint, nextPoint);

            if (segmentLength === 0) {
                state.index = nextIndex;
                state.distanceAlongSegment = 0;
            } else {
                state.distanceAlongSegment += BUS_SPEED_MPS * deltaSeconds;

                while (state.distanceAlongSegment >= segmentLength) {
                    state.distanceAlongSegment -= segmentLength;
                    state.index += state.direction;
                    
                    if (state.index + state.direction < 0 || state.index + state.direction >= route.length) {
                        state.direction *= -1;
                        break; 
                    }
                    
                    const p1 = route[state.index];
                    const p2 = route[state.index + state.direction];
                    const len = getDistance(p1, p2);
                    if (len === 0) state.distanceAlongSegment = 0; 
                }
            }

            const finalCurrent = route[state.index];
            const finalNext = route[state.index + state.direction] || route[state.index];
            const finalLen = getDistance(finalCurrent, finalNext);
            
            const t = finalLen > 0 ? state.distanceAlongSegment / finalLen : 0;
            const lat = finalCurrent[0] + (finalNext[0] - finalCurrent[0]) * t;
            const lng = finalCurrent[1] + (finalNext[1] - finalCurrent[1]) * t;
            
            setBusPos([lat, lng]);
            animationFrameId = requestAnimationFrame(animate);
        };

        animationFrameId = requestAnimationFrame(animate);
        return () => cancelAnimationFrame(animationFrameId);
    }, []);

    const handleMapClick = (latlng) => {
        const coords = [latlng.lat.toFixed(6), latlng.lng.toFixed(6)];
        setClickedMarkers((prev) => [...prev, { pos: [latlng.lat, latlng.lng], label: coords.join(', ') }]);
    };

    return (
        <div className="h-screen w-full flex flex-col">
            <header className="bg-blue-600 text-white p-4 shadow-md z-10 text-center font-bold text-xl">
                College Bus Tracker
            </header>

            <div className="flex-1 relative">
                <MapContainer 
                    center={COLLEGE_LOCATION} 
                    zoom={DEFAULT_ZOOM} 
                    style={{ height: '100%', width: '100%' }}
                    zoomControl={false}
                >
                    <TileLayer
                        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                    />
                    
                    <MapBoundsSetter />
                    {DEBUG_CLICK_COORDS && <MapClickHandler onMapClick={handleMapClick} />}

                    <Marker position={COLLEGE_LOCATION} icon={collegeIcon}>
                        <Popup>KLE Institute of Technology</Popup>
                    </Marker>

                    <Marker position={BUS_PARKING_LOCATION} icon={parkingIcon}>
                        <Popup>College bus parking</Popup>
                    </Marker>

                    <Marker position={busPos} icon={busIcon}>
                        <Popup>Bus is here!</Popup>
                    </Marker>

                    {clickedMarkers.map((marker, idx) => (
                        <Marker key={idx} position={marker.pos} icon={debugIcon}>
                            <Popup>{marker.label}</Popup>
                        </Marker>
                    ))}
                </MapContainer>

                <div className="absolute bottom-8 left-1/2 -translate-x-1/2 bg-white p-4 rounded-2xl shadow-xl border-2 border-blue-500 w-11/12 max-w-md z-[1000] text-center">
                    <p className="text-gray-600 font-medium">Estimated Arrival</p>
                    <p className="text-2xl font-bold text-blue-600">5 Mins</p>
                </div>
            </div>
        </div>
    );
};

export default StudentView;
