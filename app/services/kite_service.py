# app/services/kite_service.py
import os
from dotenv import load_dotenv
from kiteconnect import KiteConnect

TOKEN_FILE = "kite_access_token.txt"
load_dotenv()

# Retrieve the configuration values
api_key = os.getenv("KITE_API_KEY")
api_secret = os.getenv("KITE_API_SECRET")

class KiteManager:
    def __init__(self):
        # Substitute with your actual config/settings pulling mechanism
        self.api_key = api_key
        self.api_secret = api_secret
        self._client = None

    def get_client(self) -> KiteConnect:
        if not self._client:
            self._client = KiteConnect(api_key=self.api_key)
            
            # Auto-Load existing daily token from file if it exists
            if os.path.exists(TOKEN_FILE):
                with open(TOKEN_FILE, "r") as f:
                    cached_token = f.read().strip()
                    if cached_token:
                        self._client.set_access_token(cached_token)
                        
        return self._client

    def generate_session(self, request_token: str):
        client = self.get_client()
        data = client.generate_session(request_token, api_secret=self.api_secret)
        return data

    def persist_access_token(self, token: str):
        """Saves the valid token to local storage and updates the current client context."""
        client = self.get_client()
        client.set_access_token(token)
        
        # Save to disk to survive backend reboots
        with open(TOKEN_FILE, "w") as f:
            f.write(token)

# Singleton Instance
kite_manager = KiteManager()
