import pika
import json
from models_contact import Contact

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='sms_queue')

def send_sms_stub(phone):
    print(f"📱 Надсилаю SMS на {phone}... (імітація)")
    return True

def callback(ch, method, properties, body):
    data = json.loads(body)
    contact = Contact.objects(id=data["id"]).first()
    if contact:
        if send_sms_stub(contact.phone):
            contact.sent = True
            contact.save()
            print(f"✅ SMS відправлено: {contact.full_name}")

channel.basic_consume(queue='sms_queue', on_message_callback=callback, auto_ack=True)

print("👂 Очікування повідомлень у sms_queue. Для виходу натисни CTRL+C")
channel.start_consuming()
