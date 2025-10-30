# WebSocket Python Server for Unreal Engine

This repository contains a simple Python WebSocket server designed to communicate with a client built in Unreal Engine. The server allows for real-time, bidirectional message exchange between Python and Unreal Engine using the WebSocket protocol.

## Features
- Accepts multiple WebSocket client connections (e.g., from Unreal Engine)
- Broadcasts messages entered in the Python console to all connected clients
- Prints messages received from clients
- Handles client disconnects gracefully

## Getting Started

### Prerequisites
- Python 3.7+
- The `websockets` library (install with `pip install websockets`)

### Running the Server
1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Install dependencies:
   ```sh
   pip install websockets
   ```
4. Start the server:
   ```sh
   python server.py
   ```
5. The server will start and listen for WebSocket connections on:
   ```
   ws://127.0.0.1:8765
   ```
   (It also listens on all network interfaces, so you can connect from other devices on your network using your computer's IP address.)

### Connecting from Unreal Engine
1. In your Unreal Engine project, use a WebSocket plugin or library.
2. Create a WebSocket subscription handler in Unreal Engine.
3. Connect to the server using the address:
   ```
   ws://<server-ip>:8765
   ```
   Replace `<server-ip>` with `127.0.0.1` if running locally, or your computer's IP address if connecting over a network.
4. Once connected, you can send and receive messages between Unreal Engine and the Python server.

### Message Exchange
- **From Python to Unreal Engine:**
  - Type a message in the Python server console and press Enter. The message will be sent as a JSON object to all connected clients.
- **From Unreal Engine to Python:**
  - Send a message from Unreal Engine via WebSocket. The server will print the received message in the console.

## Example JSON Message
Messages sent from the server are formatted as JSON:
```json
{
  "event": "custom",
  "text": "Your message here"
}
```

## Notes
- The server supports multiple simultaneous clients.
- If a client disconnects or an error occurs, the server will remove the client from the active list.
- You can modify the server code to handle custom message types or events as needed.
