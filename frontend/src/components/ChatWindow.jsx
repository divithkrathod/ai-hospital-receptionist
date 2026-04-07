import { useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble.jsx";

function TypingDots({ isBootstrapping }) {
  return (
    <div className="flex items-center gap-1 rounded-2xl rounded-bl-none border border-slate-200 bg-white px-4 py-3 shadow-sm">
      <span className="sr-only">
        {isBootstrapping ? "Connecting" : "Assistant is typing"}
      </span>
      <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:-0.3s]" />
      <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:-0.15s]" />
      <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400" />
    </div>
  );
}

export default function ChatWindow({ messages, isBootstrapping, isSending }) {
  const bottomRef = useRef(null);
  const showTyping = isBootstrapping || isSending;

  // ✅ FIX 1: Auto scroll
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isSending]);

  return (
    <div className="flex min-h-0 flex-1 flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm">
      
      {/* Header */}
      <header className="rounded-t-2xl bg-gradient-to-r from-hospital-primary to-[#2387a8] px-4 py-4 text-white shadow-inner">
        <div className="flex items-center gap-2">
          <span className="text-2xl">🏥</span>
          <div>
            <h1 className="text-lg font-semibold">
              CityCare Hospital — Reception
            </h1>
            <p className="text-xs text-white/90">
              Private intake — not a substitute for emergency care.
            </p>
          </div>
        </div>
      </header>

      {/* Chat Body */}
      <div className="min-h-0 flex-1 space-y-4 overflow-y-auto bg-slate-50/80 p-4">
        
        {/* ✅ FIX 2: Safe rendering */}
        {messages.map((m, index) => (
          <MessageBubble
            key={m.id || index}
            role={m.role}
            content={m.content}
            timestamp={m.timestamp}
          />
        ))}

        {/* Typing Indicator */}
        {showTyping && (
          <div className="flex justify-start">
            <TypingDots isBootstrapping={isBootstrapping && !isSending} />
          </div>
        )}

        <div ref={bottomRef} />
      </div>
    </div>
  );
}