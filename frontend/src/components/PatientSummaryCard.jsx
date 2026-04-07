import WardBadge from "./WardBadge.jsx";

function formatLocalTime(iso) {
  if (!iso) return "";
  try {
    return new Date(iso).toLocaleString();
  } catch {
    return iso;
  }
}

export default function PatientSummaryCard({ patientInfo, completedAt }) {
  if (!patientInfo?.isComplete) return null;

  const accent =
    patientInfo.ward === "Emergency Ward"
      ? "border-l-red-500"
      : patientInfo.ward === "Mental Health Ward"
        ? "border-l-purple-500"
        : "border-l-green-500";

  return (
    <aside
      className={`mx-auto w-full max-w-md rounded-2xl border border-slate-200 bg-white p-6 shadow-lg transition-all duration-500 ease-out opacity-100 translate-y-0 ${accent} border-l-4`}
    >
      <div className="mb-4 flex items-center gap-2 border-b border-slate-100 pb-3">
        <span className="text-xl" aria-hidden="true">
          ✅
        </span>
        <h2 className="text-lg font-semibold text-hospital-primary">
          Patient Summary
        </h2>
      </div>

      <dl className="space-y-3 text-sm">
        <div>
          <dt className="font-medium text-slate-500">Patient Name</dt>
          <dd className="text-slate-900">{patientInfo.name || "—"}</dd>
        </div>
        <div>
          <dt className="font-medium text-slate-500">Age</dt>
          <dd className="text-slate-900">
            {patientInfo.age != null ? patientInfo.age : "—"}
          </dd>
        </div>
        <div>
          <dt className="font-medium text-slate-500">Chief Complaint</dt>
          <dd className="whitespace-pre-wrap text-slate-900">
            {patientInfo.query || "—"}
          </dd>
        </div>
        <div>
          <dt className="mb-1 font-medium text-slate-500">Ward Assignment</dt>
          <dd>
            <WardBadge ward={patientInfo.ward} />
          </dd>
        </div>
        <div>
          <dt className="font-medium text-slate-500">Completed</dt>
          <dd className="text-slate-700">{formatLocalTime(completedAt)}</dd>
        </div>
      </dl>
    </aside>
  );
}
