import { useState } from "react";
import {
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
} from "firebase/auth";
import { doc, setDoc, getDoc } from "firebase/firestore";
import { auth, db } from "../firebase/firebase";
import ThreeBackground from "../components/ThreeBackground";

export default function Login({ onLogin }) {
  const [isSignUp, setIsSignUp] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  // College email domain allowed (default kleit.ac.in)
  const allowedDomain = import.meta.env.VITE_ALLOWED_EMAIL_DOMAIN || "kleit.ac.in";

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    // Normalise the email so trailing spaces or capital letters do not fail.
    const cleanEmail = email.trim().toLowerCase();

    // 1. Verify email ends with the official college domain
    if (!cleanEmail.endsWith(`@${allowedDomain.toLowerCase()}`)) {
      setError(`Only official college emails (@${allowedDomain}) are allowed.`);
      return;
    }

    setLoading(true);

    try {
      if (isSignUp) {
        // Create user in Firebase Auth
        const cred = await createUserWithEmailAndPassword(auth, cleanEmail, password);
        // Create user document in Firestore with role "student"
        await setDoc(doc(db, "users", cred.user.uid), {
          email: cred.user.email,
          role: "student",
          createdAt: new Date().toISOString(),
        });
        onLogin(cred.user, "student");
      } else {
        // Sign in existing user
        const cred = await signInWithEmailAndPassword(auth, cleanEmail, password);
        // Fetch user role from Firestore
        const userDoc = await getDoc(doc(db, "users", cred.user.uid));
        const role = userDoc.exists() ? userDoc.data().role : "student";
        onLogin(cred.user, role);
      }
    } catch (err) {
      setError(err.message.replace("Firebase: ", ""));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="relative min-h-dvh flex items-center justify-center p-4 overflow-hidden">
      {/* 3D Animated Background */}
      <ThreeBackground />

      {/* Glassmorphism Login Card */}
      <div className="relative z-10 bg-white/10 backdrop-blur-xl border border-white/20 p-8 rounded-3xl shadow-2xl w-full max-w-sm text-white">
        <h1 className="text-2xl font-bold text-center mb-1 tracking-tight">
          KLEIT Bus Tracker
        </h1>
        <p className="text-sm text-blue-200 text-center mb-8 opacity-80">
          {isSignUp ? "Create a student account" : "Sign in to track your bus"}
        </p>

        {error && (
          <div className="bg-red-500/20 text-red-200 p-3 text-xs rounded-xl mb-6 border border-red-500/30 backdrop-blur-md">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-xs font-medium text-blue-100 mb-1.5 ml-1">
              College Email
            </label>
            <input
              type="email"
              required
              placeholder={`usn@${allowedDomain}`}
              className="w-full px-4 py-3 text-sm bg-white/5 border border-white/10 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-400 text-white placeholder-blue-300/50 transition-all"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-blue-100 mb-1.5 ml-1">
              Password
            </label>
            <input
              type="password"
              required
              placeholder="••••••••"
              className="w-full px-4 py-3 text-sm bg-white/5 border border-white/10 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-400 text-white placeholder-blue-300/50 transition-all"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-500 hover:bg-blue-400 text-white font-bold py-3 rounded-xl text-sm transition-all active:scale-95 disabled:opacity-50 shadow-lg shadow-blue-500/30"
          >
            {loading ? "Processing..." : isSignUp ? "Create Account" : "Sign In"}
          </button>
        </form>

        <div className="mt-6 text-center">
          <button
            type="button"
            onClick={() => {
              setIsSignUp(!isSignUp);
              setError("");
            }}
            className="text-xs text-blue-300 hover:text-white transition-colors duration-200"
          >
            {isSignUp
              ? "Already have an account? Sign In"
              : "Need an account? Sign Up"}
          </button>
        </div>
      </div>
    </div>
  );
}