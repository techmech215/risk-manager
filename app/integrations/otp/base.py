from abc import ABC, abstractmethod


class OTPService(ABC):

    @abstractmethod
    async def send_otp(self, phone: str, otp: str) -> None:
        pass