import { useEffect, useState } from "react";

function formatTime(iso) {
  try {
    return new Date(iso).toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return "";
  }
}

export default function MessageBubble({ role, content, timestamp }) {
  const [mounted, setMounted] = useState(false);
  useEffect(() => {
    const id = requestAnimationFrame(() => setMounted(true));
    return () => cancelAnimationFrame(id);
  }, []);

  const isUser = role === "user";

  return (
    <div
      className={`flex w-full ${isUser ? "justify-end" : "justify-start"} transition-all duration-300 ease-out ${
        mounted ? "translate-y-0 opacity-100" : "translate-y-2 opacity-0"
      }`}
    >
      <div className={`flex max-w-[85%] gap-2 ${isUser ? "flex-row-reverse" : "flex-row"}`}>
        {!isUser && (
          <div
            className="mt-1 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-hospital-secondary text-lg shadow-sm"
            aria-hidden="true"
          >
            🏥
          </div>
        )}
        <div className="flex flex-col gap-1">
          <div
            className={`rounded-2xl px-4 py-2.5 text-sm leading-relaxed shadow-sm ${
              isUser
                ? "rounded-br-none bg-teal-600 text-white"
                : "rounded-bl-none border border-slate-200 bg-white text-slate-900"
            }`}
          >
            {content}
          </div>
          <span className={`text-xs text-slate-400 ${isUser ? "text-right" : "text-left"}`}>
            {formatTime(timestamp)}
          </span>
        </div>
      </div>
    </div>
  );
}
