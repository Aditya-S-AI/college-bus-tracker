import { useState, useEffect } from "react";
import { onAuthStateChanged, signOut } from "firebase/auth";
import { doc, getDoc } from "firebase/firestore";
import { auth, db } from "./firebase/firebase";

import Login from "./pages/Login";
import StudentView from "./pages/StudentView";
import DriverView from "./pages/DriverView";
import AdminView from "./pages/AdminView";
import { ThemeProvider } from "./context/ThemeContext";

export default function App() {
  const [user, setUser] = useState(null);
  const [role, setRole] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Listen for Firebase Auth changes
    const unsubscribe = onAuthStateChanged(auth, async (currentUser) => {
      if (currentUser) {
        setUser(currentUser);
        // Fetch the user's role from Firestore
        try {
          const userDoc = await getDoc(doc(db, "users", currentUser.uid));
          if (userDoc.exists()) {
            setRole(userDoc.data().role || "student");
          } else {
            setRole("student");
          }
        } catch (err) {
          console.error("Error fetching user role:", err);
          setRole("student");
        }
      } else {
        setUser(null);
        setRole(null);
      }
      setLoading(false);
    });

    return () => unsubscribe();
  }, []);

  const handleSignOut = () => {
    signOut(auth);
  };

  // Show a simple loading screen while checking auth
  if (loading) {
    return (
      <ThemeProvider>
        <div className="min-h-dvh flex items-center justify-center bg-gray-100 dark:bg-slate-900 transition-colors duration-300">
          <div className="text-sm font-semibold text-blue-600 dark:text-blue-400 animate-pulse">
            Loading KLEIT Bus Tracker...
          </div>
        </div>
      </ThemeProvider>
    );
  }

  // If not logged in, show Login Page
  if (!user) {
    return (
      <Login
        onLogin={(loggedUser, userRole) => {
          setUser(loggedUser);
          setRole(userRole);
        }}
      />
    );
  }

  // Route to the correct view based on the user's role
  if (role === "driver") {
    return <DriverView user={user} onSignOut={handleSignOut} />;
  }

  if (role === "admin") {
    return <AdminView user={user} onSignOut={handleSignOut} />;
  }

  // Default to Student View
  return <StudentView user={user} onSignOut={handleSignOut} />;
}