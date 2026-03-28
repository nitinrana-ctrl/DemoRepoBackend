import firebase_admin
from firebase_admin import credentials, messaging
from core.config import settings

# Initialize Firebase only once
if not firebase_admin._apps:
    cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS)
    firebase_admin.initialize_app(cred)


def send_push_notification(token: str, title: str, body: str):
    try:
        message = messaging.Message(
            notification=messaging.Notification(
                title=title,
                body=body
            ),
            token=token
        )

        response = messaging.send(message)
        print(f"✅ Notification sent: {response}")

    except Exception as e:
        print(f"❌ Firebase error: {e}")