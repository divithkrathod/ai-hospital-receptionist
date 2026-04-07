const BASE_URL = "http://localhost:8000";

export async function sendMessageAPI(message) {
  const response = await fetch(`${BASE_URL}/api/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message }),
  });

  if (!response.ok) {
    const errorBody = await response.text();
    throw new Error(
      `Chat request failed (${response.status} ${response.statusText}): ${errorBody}`
    );
  }

  return response.json();
}
