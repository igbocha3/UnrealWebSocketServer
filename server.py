import asyncio
import json

import websockets


clients = set()

async def handler(ws, path=None):
    """
    Handles incoming WebSocket connections from clients.
    Adds the client to the set, prints connection info, and listens for messages.
    Removes the client on disconnect or error.
    Args:
        ws: The WebSocket connection object.
        path: Optional path parameter (for compatibility with some libraries).
    """
    try:
        addr = getattr(ws, "remote_address", None)
        if not addr:
            try:
                addr = (ws.remote_address[0], ws.remote_address[1])
            except Exception:
                addr = "unknown"
        print("Client connected:", addr)
        clients.add(ws)
        print("Clients now:", len(clients))

        async for msg in ws:
            print("From client:", msg)

    except Exception as e:
        print("Conn error:", e)
    finally:
        clients.discard(ws)
        print("Client disconnected. Clients now:", len(clients))


async def stdin_sender():
    """
    Reads user input from the console and sends it as a JSON message
    to all connected WebSocket clients.
    """
    loop = asyncio.get_event_loop()
    while True:
        # Wait for user input in the console
        msg = await loop.run_in_executor(None, input)
        if not msg:
            continue
        payload = json.dumps({"event": "custom", "text": msg})
        # Send the message safely to all connected clients
        targets = [asyncio.create_task(send_safe(c, payload)) for c in list(clients)]
        if targets:
            await asyncio.gather(*targets)


async def send_safe(ws, payload):
    """
    Sends a message to a WebSocket client.
    Removes the client if sending fails.
    Args:
        ws: The WebSocket connection object.
        payload: The message to send (as a string).
    """
    try:
        await ws.send(payload)
    except Exception as e:
        print("Send error. Removing client. Error:", e)
        clients.discard(ws)


async def main():
    """
    Starts the WebSocket server on all network interfaces (0.0.0.0:8765).
    Runs the input sender to broadcast console messages to clients.
    Shuts down the server gracefully on exit.
    """
    # Listen on all interfaces; clients should connect via real IP or localhost/127.0.0.1
    server = await websockets.serve(handler, "0.0.0.0", 8765)
    print("Server running on ws://127.0.0.1:8765")
    try:
        await stdin_sender()
    finally:
        server.close()
        await server.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())
