# alert_module/fire_alert.py
from twilio.rest import Client

# Twilio credentials
account_sid = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
auth_token = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
twilio_number = 'xxxxxxxxxx'        # Your Twilio number
fire_service_number = 'xxxxxxxxxx'  # Fire service number

client = Client(account_sid, auth_token)

def send_alert(location_name=None):
    """
    Send fire alert via SMS and call. Includes location name if available.
    """
    # Build SMS body
    body = "🔥 Fire detected! Immediate action required!"
    if location_name:
        body += f"\n🌍 Location: {location_name}"

    # Send SMS
    message = client.messages.create(
        body=body,
        from_=twilio_number,
        to=fire_service_number
    )
    print("✅ Alert sent!")

    # Make a call if location name is available
    if location_name:
        call = client.calls.create(
            twiml=f'<Response><Say>Fire detected! Please respond immediately! Location: {location_name}</Say></Response>',
            from_=twilio_number,
            to=fire_service_number
        )
        print("📞 Call initiated to fire service")
    else:
        print("⚠️ Location name not available, skipping call")