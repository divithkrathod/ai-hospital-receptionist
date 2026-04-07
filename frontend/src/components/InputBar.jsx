import { useState } from "react";

export default function InputBar({ onSend, isBootstrapping, isSending }) {
  const [value, setValue] = useState("");
  const busy = isBootstrapping || isSending;

  const submit = () => {
    if (busy) return;
    const t = value.trim();
    if (!t) return;
    onSend(t);
    setValue("");
  };

  return (
    <div className="border-t border-slate-200 bg-white p-3 shadow-[0_-4px_20px_rgba(15,23,42,0.06)]">
      <div className="mx-auto flex max-w-4xl gap-2">
        <input
          type="text"
          className="flex-1 rounded-xl border border-slate-200 px-4 py-3 text-sm shadow-sm focus:border-teal-500 focus:outline-none focus:ring-2 focus:ring-teal-500/30 disabled:cursor-not-allowed disabled:bg-slate-50"
          placeholder="Type your message..."
          value={value}
          disabled={isSending}
          onChange={(e) => setValue(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              submit();
            }
          }}
          aria-label="Message"
        />
        <button
          type="button"
          onClick={submit}
          disabled={busy || !value.trim()}
          className="inline-flex min-w-[96px] items-center justify-center rounded-xl bg-hospital-primary px-5 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-[#155a73] focus:outline-none focus:ring-2 focus:ring-teal-500/40 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {isSending ? (
            <span className="inline-flex items-center gap-2">
              <svg
                className="h-4 w-4 animate-spin"
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                aria-hidden="true"
              >
                <circle
                  className="opacity-25"
                  cx="12"
                  cy="12"
                  r="10"
                  stroke="currentColor"
                  strokeWidth="4"
                />
                <path
                  className="opacity-75"
                  fill="currentColor"
                  d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
                />
              </svg>
              Sending
            </span>
          ) : (
            "Send"
          )}
        </button>
      </div>
    </div>
  );
}
