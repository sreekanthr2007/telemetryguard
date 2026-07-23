// API and WebSocket Client for TelemetryGuard Backend
const API_BASE = "http://localhost:8000/api";

export async function fetchScenarios() {
  const res = await fetch(`${API_BASE}/simulator/scenarios`);
  return res.json();
}

export async function triggerScenario(scenarioId) {
  const res = await fetch(`${API_BASE}/simulator/trigger/${scenarioId}`, {
    method: "POST",
  });
  return res.json();
}

export function connectWebSocket(onAlertReceived) {
  const ws = new WebSocket("ws://localhost:8000/ws/alerts");
  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    onAlertReceived(data);
  };
  return ws;
}
