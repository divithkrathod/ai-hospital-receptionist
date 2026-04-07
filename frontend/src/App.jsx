import ChatWindow from "./components/ChatWindow.jsx";
import InputBar from "./components/InputBar.jsx";
import PatientSummaryCard from "./components/PatientSummaryCard.jsx";
import { useChat } from "./hooks/useChat.js";

export default function App() {
  const {
    messages,
    patientInfo,
    completedAt,
    isBootstrapping,
    isSending,
    error,
    sendMessage,
    resetSession,
  } = useChat();

  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-slate-50 px-4 py-6">
      <div className="flex w-full max-w-3xl flex-col gap-3">
        <div className="flex shrink-0 items-center justify-between gap-2">
          <div className="min-w-0 flex-1">
            {error ? (
              <p className="text-xs text-amber-800" role="status">
                {error}
              </p>
            ) : null}
          </div>
          <div className="shrink-0">
            <button
              type="button"
              onClick={resetSession}
              disabled={isBootstrapping}
              className="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-medium text-slate-600 shadow-sm hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-50"
            >
              New session
            </button>
          </div>
        </div>

        <div className="flex min-h-[50vh] w-full flex-col md:min-h-[60vh]">
          <ChatWindow
            messages={messages}
            isBootstrapping={isBootstrapping}
            isSending={isSending}
          />
          <InputBar
            onSend={sendMessage}
            isBootstrapping={isBootstrapping}
            isSending={isSending}
          />
        </div>

        <div className="w-full pb-2">
          <PatientSummaryCard
            patientInfo={patientInfo}
            completedAt={completedAt}
          />
        </div>
      </div>
    </div>
  );
}
