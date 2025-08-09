import asyncio
from src.network.p2p import P2PNetwork
from src.agents.worker import WorkerAgent
from src.blockchain.ledger import BlockchainLedger

async def main():
    network = P2PNetwork(port=9000)
    blockchain = BlockchainLedger()
    worker = WorkerAgent(network, blockchain)

    await network.start()
    await worker.start()

if __name__ == "__main__":
    asyncio.run(main())
