import os
from twilio.rest import Client

def make_call(to_number: str, message: str) -> str:
    """Make a phone call using Twilio and read the message via TTS."""
    account_sid = os.environ["TWILIO_ACCOUNT_SID"]
    auth_token = os.environ["TWILIO_AUTH_TOKEN"]
    from_number = os.environ["TWILIO_PHONE_NUMBER"]

    client = Client(account_sid, auth_token)

    twiml = f"""<Response>
    <Say voice="Polly.Joanna">{message}</Say>
</Response>"""

    call = client.calls.create(
        to=to_number,
        from_=from_number,
        twiml=twiml
    )

    return call.sid
