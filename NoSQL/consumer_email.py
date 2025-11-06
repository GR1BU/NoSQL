import pika
import json
from models_contact import Contact

# Підключення до RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='email_queue')

def send_email_stub(email):
    print(f"📧 Надсилаю email на {email}... (імітація)")
    return True

def callback(ch, method, properties, body):
    data = json.loads(body)
    contact = Contact.objects(id=data["id"]).first()
    if contact:
        if send_email_stub(contact.email):
            contact.sent = True
            contact.save()
            print(f"✅ Email відправлено: {contact.full_name}")

channel.basic_consume(queue='email_queue', on_message_callback=callback, auto_ack=True)

print("👂 Очікування повідомлень у email_queue. Для виходу натисни CTRL+C")
channel.start_consuming()
