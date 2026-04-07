import { useState } from "react";
import { sendMessageAPI } from "../api";

export const useChat = () => {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [patientInfo] = useState(null);
  const [completedAt] = useState(null);

  const sendMessage = async (userInput) => {
    const message = userInput.trim();
    if (!message || loading) return;

    setLoading(true);
    setError(null);
    setMessages((prev) => [...prev, { role: "user", content: message }]);

    try {
      const data = await sendMessageAPI(message);
      setMessages((prev) => [...prev, { role: "assistant", content: data.reply }]);
    } catch (err) {
      const errorMessage =
        err instanceof Error ? err.message : "Unexpected error while contacting backend.";
      setError(errorMessage);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "I encountered an error while processing your request. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const resetSession = () => {
    setMessages([]);
    setError(null);
  };

  return {
    messages,
    patientInfo,
    completedAt,
    sendMessage,
    isSending: loading,
    isBootstrapping: false,
    error,
    resetSession,
  };
};