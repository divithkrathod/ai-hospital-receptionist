const STYLES = {
  "Emergency Ward": {
    className:
      "bg-red-100 text-red-700 border-red-300 border",
    emoji: "🚨",
  },
  "Mental Health Ward": {
    className:
      "bg-purple-100 text-purple-700 border-purple-300 border",
    emoji: "🧠",
  },
  "General Ward": {
    className:
      "bg-green-100 text-green-700 border-green-300 border",
    emoji: "🏥",
  },
};

export default function WardBadge({ ward }) {
  const key = ward && STYLES[ward] ? ward : "General Ward";
  const cfg = STYLES[key];

  return (
    <span
      className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-sm font-bold ${cfg.className}`}
    >
      <span aria-hidden="true">{cfg.emoji}</span>
      {ward || "General Ward"}
    </span>
  );
}
