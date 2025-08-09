import asyncio

class WorkerAgent:
    def __init__(self, network, blockchain):
        self.network = network
        self.blockchain = blockchain

    async def start(self):
        while True:
            print("[Worker] Ready to process tasks...")
            await asyncio.sleep(5)
