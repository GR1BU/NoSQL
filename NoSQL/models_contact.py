from mongoengine import Document, StringField, BooleanField, connect, EnumField
from enum import Enum

# Підключення до MongoDB Atlas
connect(
    db="contacts_db",
    host="mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority"
)

class PreferredMethod(str, Enum):
    EMAIL = "email"
    SMS = "sms"

class Contact(Document):
    full_name = StringField(required=True)
    email = StringField(required=True)
    phone = StringField(required=True)
    preferred_method = EnumField(PreferredMethod, default=PreferredMethod.EMAIL)
    sent = BooleanField(default=False)
