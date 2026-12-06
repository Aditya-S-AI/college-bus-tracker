import { useState, useEffect } from "react";
import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import L from "leaflet";
import { collection, addDoc, updateDoc, deleteDoc, doc, getDocs, onSnapshot, query, where } from "firebase/firestore";
import { db } from "../firebase/firebase";
import {
  BUS_DETAILS,
  BUS_PARKING_LOCATION,
  COLLEGE_LOCATION,
  DEFAULT_ZOOM,
  getBusById,
} from "../config";

// Leaflet marker icons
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
const busIcon = createEmojiIcon("🚌", "border-green-500");

// Tab types
const TABS = {
  BUSES: "buses",
  DRIVERS: "drivers",
  STUDENTS: "students",
  ROUTES: "routes",
};

export default function AdminView({ user, onSignOut }) {
  const [activeTab, setActiveTab] = useState(TABS.BUSES);
  const [liveBuses, setLiveBuses] = useState({});
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({});
  const [editingId, setEditingId] = useState(null);
  const [loading, setLoading] = useState(false);

  // Fetch live buses on mount
  useEffect(() => {
    const unsubscribe = onSnapshot(collection(db, "buses"), (snapshot) => {
      const nextBuses = {};
      snapshot.forEach((busDoc) => {
        nextBuses[busDoc.id] = busDoc.data();
      });
      setLiveBuses(nextBuses);
    });

    return () => unsubscribe();
  }, []);

  // Load existing records when switching tabs
  useEffect(() => {
    if (activeTab === TABS.DRIVERS) loadDrivers();
    if (activeTab === TABS.STUDENTS) loadStudents();
    if (activeTab === TABS.ROUTES) loadRoutes();
  }, [activeTab]);

  // CRUD operations
  const loadDrivers = async () => {
    setLoading(true);
    try {
      const driversSnapshot = await getDocs(collection(db, "users"));
      const drivers = driversSnapshot.docs.map(doc => ({ id: doc.id, ...doc.data() }));
      setFormData({ drivers });
    } catch (err) {
      console.error("Error loading drivers:", err);
    }
    setLoading(false);
  };

  const loadStudents = async () => {
    setLoading(true);
    try {
      const studentsSnapshot = await getDocs(collection(db, "users"));
      const students = studentsSnapshot.docs
        .map(doc => ({ id: doc.id, ...doc.data() }))
        .filter(user => user.role === "student");
      setFormData({ students });
    } catch (err) {
      console.error("Error loading students:", err);
    }
    setLoading(false);
  };

  const loadRoutes = async () => {
    setLoading(true);
    try {
      const routesSnapshot = await getDocs(collection(db, "routes"));
      const routes = routesSnapshot.docs.map(doc => ({ id: doc.id, ...doc.data() }));
      setFormData({ routes });
    } catch (err) {
      console.error("Error loading routes:", err);
    }
    setLoading(false);
  };

  const handleCreate = (tab) => {
    setEditingId(null);
    setFormData({});

    if (tab === TABS.BUSES) {
      setFormData({
        id: "",
        name: "",
        driverName: "",
        registration: "",
        route: "",
        stops: 0,
        via: [],
        experience: ""
      });
    } else if (tab === TABS.DRIVERS) {
      setFormData({
        email: "",
        name: "",
        role: "driver"
      });
    } else if (tab === TABS.STUDENTS) {
      setFormData({
        email: "",
        name: "",
        role: "student"
      });
    } else if (tab === TABS.ROUTES) {
      setFormData({
        id: "",
        name: "",
        stops: 0,
        via: [],
        description: ""
      });
    }

    setShowModal(true);
  };

  const handleEdit = (tab, id) => {
    setLoading(true);
    if (tab === TABS.BUSES) {
      const bus = getBusById(id);
      if (bus) {
        setEditingId(id);
        setFormData({ ...bus });
        setShowModal(true);
      }
    } else if (tab === TABS.DRIVERS || tab === TABS.STUDENTS) {
      const record = formData[tab]?.find(r => r.id === id);
      if (record) {
        setEditingId(id);
        setFormData({ ...record });
        setShowModal(true);
      }
    } else if (tab === TABS.ROUTES) {
      const route = formData.routes?.find(r => r.id === id);
      if (route) {
        setEditingId(id);
        setFormData({ ...route });
        setShowModal(true);
      }
    }
    setLoading(false);
  };

  const handleDelete = async (tab, id) => {
    if (!confirm("Are you sure you want to delete this record?")) return;

    setLoading(true);
    try {
      if (tab === TABS.BUSES) {
        await deleteDoc(doc(db, "buses", id));
      } else if (tab === TABS.DRIVERS) {
        await updateDoc(doc(db, "users", id), { role: "student" });
      } else if (tab === TABS.STUDENTS) {
        await deleteDoc(doc(db, "users", id));
      } else if (tab === TABS.ROUTES) {
        await deleteDoc(doc(db, "routes", id));
      }
      // Refresh the list
      if (tab === TABS.DRIVERS) loadDrivers();
      if (tab === TABS.STUDENTS) loadStudents();
      if (tab === TABS.ROUTES) loadRoutes();
    } catch (err) {
      console.error("Error deleting record:", err);
      alert("Failed to delete: " + err.message);
    }
    setLoading(false);
  };

  const handleSave = async () => {
    setLoading(true);
    try {
      if (activeTab === TABS.BUSES) {
        const busData = {
          name: formData.name,
          driverName: formData.driverName,
          registration: formData.registration,
          route: formData.route,
          stops: Number(formData.stops),
          via: formData.via || [],
          experience: formData.experience || ""
        };

        if (editingId) {
          await updateDoc(doc(db, "buses", editingId), busData);
        } else {
          await addDoc(collection(db, "buses"), busData);
        }
      } else if (activeTab === TABS.DRIVERS) {
        await addDoc(collection(db, "users"), {
          email: formData.email,
          name: formData.name,
          role: formData.role,
          createdAt: new Date().toISOString()
        });
      } else if (activeTab === TABS.STUDENTS) {
        await addDoc(collection(db, "users"), {
          email: formData.email,
          name: formData.name,
          role: formData.role,
          createdAt: new Date().toISOString()
        });
      } else if (activeTab === TABS.ROUTES) {
        const routeData = {
          name: formData.name,
          stops: Number(formData.stops),
          via: formData.via || [],
          description: formData.description || ""
        };

        if (editingId) {
          await updateDoc(doc(db, "routes", editingId), routeData);
        } else {
          await addDoc(collection(db, "routes"), routeData);
        }
      }

      setShowModal(false);
      // Refresh the list
      if (activeTab === TABS.DRIVERS) loadDrivers();
      if (activeTab === TABS.STUDENTS) loadStudents();
      if (activeTab === TABS.ROUTES) loadRoutes();
    } catch (err) {
      console.error("Error saving record:", err);
      alert("Failed to save: " + err.message);
    }
    setLoading(false);
  };

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleViaChange = (e) => {
    const via = e.target.value.split(',').map(s => s.trim()).filter(s => s);
    setFormData(prev => ({
      ...prev,
      via
    }));
  };

  // Render functions for different tabs
  const renderBusesList = () => {
    return (
      <div className="space-y-3">
        {BUS_DETAILS.map((bus) => {
          const active = liveBuses[bus.id]?.active;
          const position = liveBuses[bus.id]
            ? [liveBuses[bus.id].lat, liveBuses[bus.id].lng]
            : BUS_PARKING_LOCATION;

          return (
            <div key={bus.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h4 className="font-bold text-gray-800">{bus.name}</h4>
                  <p className="text-sm text-gray-600">{bus.registration}</p>
                  <p className="text-xs text-gray-500 mt-1">Route: {bus.route}</p>
                  <p className="text-xs text-gray-500">Stops: {bus.stops}</p>
                  {active && (
                    <span className="inline-block mt-2 px-2 py-1 bg-green-100 text-green-700 text-xs rounded-full">
                      🟢 Active on Route
                    </span>
                  )}
                </div>
                <div className="flex gap-2 ml-4">
                  <button
                    onClick={() => handleEdit(TABS.BUSES, bus.id)}
                    className="text-blue-600 hover:bg-blue-50 px-3 py-1 rounded text-sm"
                  >
                    Edit
                  </button>
                  <button
                    onClick={() => handleDelete(TABS.BUSES, bus.id)}
                    className="text-red-600 hover:bg-red-50 px-3 py-1 rounded text-sm"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    );
  };

  const renderDriversList = () => {
    const drivers = formData.drivers || [];
    return (
      <div className="space-y-3">
        {drivers.length === 0 ? (
          <p className="text-gray-500 text-sm text-center py-4">No drivers found</p>
        ) : (
          drivers.map(driver => (
            <div key={driver.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h4 className="font-bold text-gray-800">{driver.name || driver.email}</h4>
                  <p className="text-sm text-gray-600">{driver.email}</p>
                  <p className="text-xs text-gray-500 mt-1">Role: {driver.role}</p>
                </div>
                <div className="flex gap-2 ml-4">
                  <button
                    onClick={() => handleEdit(TABS.DRIVERS, driver.id)}
                    className="text-blue-600 hover:bg-blue-50 px-3 py-1 rounded text-sm"
                  >
                    Edit
                  </button>
                  <button
                    onClick={() => handleDelete(TABS.DRIVERS, driver.id)}
                    className="text-red-600 hover:bg-red-50 px-3 py-1 rounded text-sm"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    );
  };

  const renderStudentsList = () => {
    const students = formData.students || [];
    return (
      <div className="space-y-3">
        {students.length === 0 ? (
          <p className="text-gray-500 text-sm text-center py-4">No students found</p>
        ) : (
          students.map(student => (
            <div key={student.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h4 className="font-bold text-gray-800">{student.name || student.email}</h4>
                  <p className="text-sm text-gray-600">{student.email}</p>
                  <p className="text-xs text-gray-500 mt-1">Role: {student.role}</p>
                </div>
                <div className="flex gap-2 ml-4">
                  <button
                    onClick={() => handleEdit(TABS.STUDENTS, student.id)}
                    className="text-blue-600 hover:bg-blue-50 px-3 py-1 rounded text-sm"
                  >
                    Edit
                  </button>
                  <button
                    onClick={() => handleDelete(TABS.STUDENTS, student.id)}
                    className="text-red-600 hover:bg-red-50 px-3 py-1 rounded text-sm"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    );
  };

  const renderRoutesList = () => {
    const routes = formData.routes || [];
    return (
      <div className="space-y-3">
        {routes.length === 0 ? (
          <p className="text-gray-500 text-sm text-center py-4">No routes found</p>
        ) : (
          routes.map(route => (
            <div key={route.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h4 className="font-bold text-gray-800">{route.name}</h4>
                  <p className="text-sm text-gray-600">{route.description || "No description"}</p>
                  <p className="text-xs text-gray-500 mt-1">Stops: {route.stops}</p>
                  {route.via && route.via.length > 0 && (
                    <p className="text-xs text-gray-500">Via: {route.via.join(', ')}</p>
                  )}
                </div>
                <div className="flex gap-2 ml-4">
                  <button
                    onClick={() => handleEdit(TABS.ROUTES, route.id)}
                    className="text-blue-600 hover:bg-blue-50 px-3 py-1 rounded text-sm"
                  >
                    Edit
                  </button>
                  <button
                    onClick={() => handleDelete(TABS.ROUTES, route.id)}
                    className="text-red-600 hover:bg-red-50 px-3 py-1 rounded text-sm"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    );
  };

  const renderModal = () => {
    if (!showModal) return null;

    const isEditing = !!editingId;

    return (
      <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
        <div className="bg-white rounded-lg shadow-xl max-w-md w-full max-h-[90vh] overflow-y-auto">
          <div className="p-4 border-b">
            <h3 className="font-bold text-lg">
              {isEditing ? "Edit" : "Create New"} {activeTab}
            </h3>
          </div>

          <div className="p-4 space-y-4">
            {activeTab === TABS.BUSES && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Bus Name</label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Driver Name</label>
                  <input
                    type="text"
                    name="driverName"
                    value={formData.driverName || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Registration Number</label>
                  <input
                    type="text"
                    name="registration"
                    value={formData.registration || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Route</label>
                  <input
                    type="text"
                    name="route"
                    value={formData.route || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Number of Stops</label>
                  <input
                    type="number"
                    name="stops"
                    value={formData.stops || 0}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Via (comma separated)</label>
                  <input
                    type="text"
                    name="via"
                    value={formData.via?.join(', ') || ''}
                    onChange={handleViaChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    placeholder="Stop 1, Stop 2, Stop 3"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Experience</label>
                  <input
                    type="text"
                    name="experience"
                    value={formData.experience || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>
              </>
            )}

            {activeTab === TABS.DRIVERS && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Email</label>
                  <input
                    type="email"
                    name="email"
                    value={formData.email || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Name</label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
              </>
            )}

            {activeTab === TABS.STUDENTS && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Email</label>
                  <input
                    type="email"
                    name="email"
                    value={formData.email || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Name</label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
              </>
            )}

            {activeTab === TABS.ROUTES && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Route Name</label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Description</label>
                  <input
                    type="text"
                    name="description"
                    value={formData.description || ""}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Number of Stops</label>
                  <input
                    type="number"
                    name="stops"
                    value={formData.stops || 0}
                    onChange={handleInputChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Via (comma separated)</label>
                  <input
                    type="text"
                    name="via"
                    value={formData.via?.join(', ') || ''}
                    onChange={handleViaChange}
                    className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                    placeholder="Stop 1, Stop 2, Stop 3"
                  />
                </div>
              </>
            )}
          </div>

          <div className="p-4 border-t flex gap-3">
            <button
              onClick={handleSave}
              disabled={loading}
              className="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 rounded-lg transition"
            >
              {loading ? "Saving..." : "Save"}
            </button>
            <button
              onClick={() => setShowModal(false)}
              disabled={loading}
              className="flex-1 bg-gray-200 hover:bg-gray-300 text-gray-800 font-bold py-2 rounded-lg transition"
            >
              Cancel
            </button>
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="min-h-dvh bg-gray-100 flex flex-col">
      {/* Header */}
      <header className="bg-purple-700 text-white p-3 rounded-lg shadow flex justify-between items-center mb-4">
        <div className="flex items-center gap-3">
          <h1 className="font-bold text-sm">Admin Dashboard</h1>
          <span className="text-xs bg-purple-600 px-2 py-1 rounded-full">Admin</span>
        </div>
        <button
          onClick={onSignOut}
          className="bg-purple-900 text-xs px-3 py-1.5 rounded hover:bg-purple-950 transition"
        >
          Sign Out
        </button>
      </header>

      {/* Main Content */}
      <div className="flex-1 flex flex-col md:flex-row gap-4 p-4 overflow-hidden">
        {/* Sidebar */}
        <div className="w-full md:w-64 bg-white rounded-lg shadow-md p-4 overflow-y-auto flex-shrink-0">
          <h2 className="font-bold text-gray-800 mb-3 text-sm">Management</h2>
          <nav className="space-y-2">
            <button
              onClick={() => setActiveTab(TABS.BUSES)}
              className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                activeTab === TABS.BUSES
                  ? "bg-purple-100 text-purple-800 font-semibold"
                  : "hover:bg-gray-100 text-gray-700"
              }`}
            >
              🚌 Buses
            </button>
            <button
              onClick={() => setActiveTab(TABS.DRIVERS)}
              className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                activeTab === TABS.DRIVERS
                  ? "bg-purple-100 text-purple-800 font-semibold"
                  : "hover:bg-gray-100 text-gray-700"
              }`}
            >
              👨‍✈️ Drivers
            </button>
            <button
              onClick={() => setActiveTab(TABS.STUDENTS)}
              className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                activeTab === TABS.STUDENTS
                  ? "bg-purple-100 text-purple-800 font-semibold"
                  : "hover:bg-gray-100 text-gray-700"
              }`}
            >
              👨‍🎓 Students
            </button>
            <button
              onClick={() => setActiveTab(TABS.ROUTES)}
              className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                activeTab === TABS.ROUTES
                  ? "bg-purple-100 text-purple-800 font-semibold"
                  : "hover:bg-gray-100 text-gray-700"
              }`}
            >
              🗺️ Routes
            </button>
          </nav>

          <div className="mt-6 pt-4 border-t">
            <button
              onClick={() => handleCreate(activeTab)}
              className="w-full bg-green-600 hover:bg-green-700 text-white font-bold py-2 rounded-lg text-sm transition flex items-center justify-center gap-2"
            >
              + Add New
            </button>
          </div>
        </div>

        {/* Content Area */}
        <div className="flex-1 bg-white rounded-lg shadow-md p-4 overflow-y-auto">
          <h2 className="font-bold text-gray-800 mb-3 text-sm capitalize">
            {activeTab} Management
          </h2>

          {activeTab === TABS.BUSES && renderBusesList()}
          {activeTab === TABS.DRIVERS && renderDriversList()}
          {activeTab === TABS.STUDENTS && renderStudentsList()}
          {activeTab === TABS.ROUTES && renderRoutesList()}

          {loading && (
            <div className="text-center py-8">
              <div className="inline-block w-6 h-6 border-2 border-purple-600 border-t-transparent rounded-full animate-spin"></div>
              <p className="text-sm text-gray-500 mt-2">Loading...</p>
            </div>
          )}
        </div>

        {/* Map Panel */}
        <div className="w-full md:w-80 bg-white rounded-lg shadow-md p-4 flex-shrink-0">
          <h2 className="font-bold text-gray-800 mb-3 text-sm">Live Bus Map</h2>
          <div className="h-64 md:h-auto rounded-lg overflow-hidden border">
            <MapContainer
              center={COLLEGE_LOCATION}
              zoom={DEFAULT_ZOOM}
              style={{ height: "100%", width: "100%" }}
              zoomControl={false}
            >
              <TileLayer
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              />

              {/* College marker */}
              <Marker position={COLLEGE_LOCATION} icon={collegeIcon}>
                <Popup>KLE Institute of Technology</Popup>
              </Marker>

              {/* Parking marker */}
              <Marker position={BUS_PARKING_LOCATION} icon={parkingIcon}>
                <Popup>Bus Parking Area</Popup>
              </Marker>

              {/* Live bus markers */}
              {Object.entries(liveBuses).map(([busId, bus]) => {
                const isActive = bus.active && typeof bus.lat === "number" && typeof bus.lng === "number";
                const position = isActive ? [bus.lat, bus.lng] : BUS_PARKING_LOCATION;
                const busDetails = getBusById(busId);

                return (
                  <Marker key={busId} position={position} icon={busIcon} zIndexOffset={1000}>
                    <Popup>
                      <strong>{busDetails?.name || busId}</strong>
                      <br />
                      Registration: {busDetails?.registration || "N/A"}
                      <br />
                      Status: {isActive ? "🟢 Active" : "🅿️ Parked"}
                      {isActive && (
                        <>
                          <br />
                          Updated: {new Date(bus.updatedAt || Date.now()).toLocaleTimeString()}
                        </>
                      )}
                    </Popup>
                  </Marker>
                );
              })}
            </MapContainer>
          </div>
        </div>
      </div>

      {renderModal()}
    </div>
  );
}
