from app.integrations.otp.base import OTPService


class TwilioOTPService(OTPService):

    async def send_otp(self, phone: str, otp: str) -> None:
        # send otp;
        print(f"========Sending OTP {otp} to {phone}========")