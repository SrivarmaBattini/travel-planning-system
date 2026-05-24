import { useState } from "react";

/**
 * Central state store for the entire trip planning flow.
 * Passed down through pages via localStorage so state
 * survives navigation between pages.
 */
export function useTripPlanning() {
  const save = (key, val) => localStorage.setItem(key, JSON.stringify(val));
  const load = (key)      => {
    try { return JSON.parse(localStorage.getItem(key)); }
    catch { return null; }
  };

  const saveConstraints   = (c)  => save("constraints", c);
  const loadConstraints   = ()   => load("constraints");
  const saveTiers         = (t)  => save("tiers", t);
  const loadTiers         = ()   => load("tiers");
  const saveSelectedCities= (sc) => save("selectedCities", sc);
  const loadSelectedCities= ()   => load("selectedCities") || [];
  const savePlans         = (p)  => save("plans", p);
  const loadPlans         = ()   => load("plans") || [];
  const saveItinerary     = (i)  => save("itinerary", i);
  const loadItinerary     = ()   => load("itinerary");

  return {
    saveConstraints, loadConstraints,
    saveTiers,       loadTiers,
    saveSelectedCities, loadSelectedCities,
    savePlans,       loadPlans,
    saveItinerary,   loadItinerary,
  };
}
