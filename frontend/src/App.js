import React from "react";
import { BrowserRouter as Router, Routes, Route, useLocation, Link } from "react-router-dom";
import InputPage from "./pages/InputPage";
import CityRankingPage from "./pages/CityRankingPage";
import PlanComparisonPage from "./pages/PlanComparisonPage";
import ItineraryPage from "./pages/ItineraryPage";
import "./styles/global.css";

function Layout({ children }) {
  const location = useLocation();
  const isHome = location.pathname === "/";

  return (
    <div className={`app-container ${isHome ? "home-bg" : "solid-bg"}`}>
      {/* Dynamic Overlay for Home */}
      {isHome && <div className="bg-overlay"></div>}
      
      {!isHome && (
        <header className="app-header-clean">
          <Link to="/" style={{ textDecoration: 'none' }}>
            <h1>✈ Travel Planner</h1>
          </Link>
          <div className="header-steps">
            <span className={location.pathname === "/cities" ? "active-step" : ""}>Select Cities</span> → 
            <span className={location.pathname === "/plans" ? "active-step" : ""}>Compare Plans</span> → 
            <span className={location.pathname === "/itinerary" ? "active-step" : ""}>Itinerary</span>
          </div>
        </header>
      )}
      <main className={`app-main ${isHome ? "hero-main" : "content-main"}`}>
        {children}
      </main>
    </div>
  );
}

export default function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/"               element={<InputPage />} />
          <Route path="/cities"         element={<CityRankingPage />} />
          <Route path="/plans"          element={<PlanComparisonPage />} />
          <Route path="/itinerary"      element={<ItineraryPage />} />
        </Routes>
      </Layout>
    </Router>
  );
}
