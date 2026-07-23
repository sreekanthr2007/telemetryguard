from typing import List
from fastapi import WebSocket

class WebSocketBroadcaster:
    """Real-time Alert Push Broadcaster for Frontend UI (Person 1: H)"""
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast_alert(self, alert_data: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(alert_data)
            except Exception:
                pass

broadcaster = WebSocketBroadcaster()
