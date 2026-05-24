export const formatCurrency = (amount) =>
  `₹${Number(amount).toLocaleString("en-IN")}`;

export const formatTime = (timeStr) => timeStr || "—";

export const formatRating = (r) => `⭐ ${Number(r).toFixed(1)}`;

export const formatDuration = (hrs) => {
  const h = Math.floor(hrs);
  const m = Math.round((hrs - h) * 60);
  return m > 0 ? `${h}h ${m}m` : `${h}h`;
};

export const capitalize = (str) =>
  str ? str.charAt(0).toUpperCase() + str.slice(1) : "";
