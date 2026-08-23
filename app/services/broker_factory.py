from app.core.config import BrokerType, settings
from app.interfaces.broker import BaseBroker, ZerodhaBroker


class BrokerFactory:
    @staticmethod
    def get_broker(broker_type: str = None) -> BaseBroker:
        target_broker = broker_type or settings.DEFAULT_BROKER

        if target_broker in [BrokerType.ZERODHA, "zerodha", "ZERODHA"]:
            return ZerodhaBroker()
        
        raise ValueError(f"Unsupported broker type: {target_broker}")