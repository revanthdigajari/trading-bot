from binance.client import Client
import time

class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret, testnet=True)

        # Fix timestamp issue safely
        server_time = self.client.get_server_time()['serverTime']
        local_time = int(time.time() * 1000)
        self.client.timestamp_offset = server_time - local_time

    def get_client(self):
        return self.client