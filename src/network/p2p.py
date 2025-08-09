import asyncio
import json

class P2PNetwork:
    def __init__(self, port):
        self.port = port
        self.peers = []

    async def start(self):
        server = await asyncio.start_server(self.handle_client, '0.0.0.0', self.port)
        print(f"[P2P] Listening on port {self.port}")
        async with server:
            await server.serve_forever()

    async def handle_client(self, reader, writer):
        data = await reader.read(1024)
        message = json.loads(data.decode())
        print(f"[P2P] Received: {message}")
        writer.close()
