import pika
from faker import Faker
from models_contact import Contact, PreferredMethod
import random
import json

fake = Faker()

# Підключення до RabbitMQ (локально)
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Створюємо черги
channel.queue_declare(queue='email_queue')
channel.queue_declare(queue='sms_queue')

for _ in range(10):  # кількість фейкових контактів
    contact = Contact(
        full_name=fake.name(),
        email=fake.email(),
        phone=fake.phone_number(),
        preferred_method=random.choice([PreferredMethod.EMAIL, PreferredMethod.SMS])
    ).save()

    contact_data = {"id": str(contact.id), "method": contact.preferred_method.value}

    # Відправляємо у різні черги
    if contact.preferred_method == PreferredMethod.EMAIL:
        channel.basic_publish(exchange='', routing_key='email_queue', body=json.dumps(contact_data))
    else:
        channel.basic_publish(exchange='', routing_key='sms_queue', body=json.dumps(contact_data))

    print(f"📤 Відправлено у чергу: {contact.full_name} ({contact.preferred_method.value})")

connection.close()
print("✅ Усі контакти створено та відправлено у RabbitMQ.")
