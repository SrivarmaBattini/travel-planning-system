import React, { useState } from "react";

const INTERESTS = ["beach", "adventure", "historical", "devotional", "nature"];
const TOUR_SPOTS = ["temples", "markets", "museums", "viewpoints", "food streets"];

export default function TripInputForm({ onSubmit, loading }) {
  const [form, setForm] = useState({
    country: "India",
    budget: "",
    numDays: "",
    numCities: "",
    interests: [],
    planningMode: "pure",
    tourSpotPreferences: [],
    numPeople: 1,
  });

  const toggle = (field, val) => {
    setForm((f) => ({
      ...f,
      [field]: f[field].includes(val)
        ? f[field].filter((v) => v !== val)
        : [...f[field], val],
    }));
  };

  const handle = (e) =>
    setForm((f) => ({ ...f, [e.target.name]: e.target.value }));

  const submit = (e) => {
    e.preventDefault();
    onSubmit({
      ...form,
      budget:    parseFloat(form.budget),
      numDays:   parseInt(form.numDays),
      numCities: parseInt(form.numCities),
      numPeople: parseInt(form.numPeople),
    });
  };

  return (
    <form onSubmit={submit}>
      <div className="form-grid">
        <div className="form-group">
          <label>Country</label>
          <input name="country" value={form.country} onChange={handle} required />
        </div>
        <div className="form-group">
          <label>Number of People</label>
          <input name="numPeople" type="number" min="1" value={form.numPeople} onChange={handle} />
        </div>
        <div className="form-group">
          <label>Total Budget (₹)</label>
          <input name="budget" type="number" placeholder="e.g. 20000" value={form.budget} onChange={handle} required />
        </div>
        <div className="form-group">
          <label>Number of Days</label>
          <input name="numDays" type="number" placeholder="e.g. 7" min="1" value={form.numDays} onChange={handle} required />
        </div>
        <div className="form-group">
          <label>Number of Cities</label>
          <input name="numCities" type="number" placeholder="e.g. 3" min="1" value={form.numCities} onChange={handle} required />
        </div>
        <div className="form-group">
          <label>Planning Mode</label>
          <select name="planningMode" value={form.planningMode} onChange={handle}>
            <option value="pure">Pure Interest Mode</option>
            <option value="tour">City Tour Mode</option>
          </select>
        </div>
      </div>

      <div className="form-group">
        <label>Interests (select at least one)</label>
        <div className="interest-tags">
          {INTERESTS.map((i) => (
            <span
              key={i}
              className={`interest-tag ${form.interests.includes(i) ? "selected" : ""}`}
              onClick={() => toggle("interests", i)}
            >
              {i}
            </span>
          ))}
        </div>
      </div>

      {form.planningMode === "tour" && (
        <div className="form-group">
          <label>Tour Spot Preferences (optional)</label>
          <div className="interest-tags">
            {TOUR_SPOTS.map((s) => (
              <span
                key={s}
                className={`interest-tag ${form.tourSpotPreferences.includes(s) ? "selected" : ""}`}
                onClick={() => toggle("tourSpotPreferences", s)}
              >
                {s}
              </span>
            ))}
          </div>
        </div>
      )}

      <div className="flex-row flex-end mt-20">
        <button className="btn btn-primary" type="submit" disabled={loading || form.interests.length === 0}>
          {loading ? "Generating..." : "Generate Plans →"}
        </button>
      </div>
    </form>
  );
}
