import React from "react";

export default function ConflictWarning({ warnings }) {
  if (!warnings || warnings.length === 0) return null;
  return (
    <div className="warning-box">
      <h4>⚠ Input Conflict Detected</h4>
      <ul>
        {warnings.map((w, i) => (
          <li key={i}>{w}</li>
        ))}
      </ul>
    </div>
  );
}
