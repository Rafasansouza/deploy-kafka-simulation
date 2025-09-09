from kafka import KafkaProducer
from faker import Faker
import json
import time
import random

fake = Faker()

producer = KafkaProducer(
    bootstrap_servers=['kafka:9092'],
    api_version=(3, 8, 0),
    value_serializer=lambda x: json.dumps(x).encode('utf-8'),
    key_serializer=lambda y: str(y).encode('utf-8')
)

def generate_temperature_data():
    return {
        'sensor_id': random.randint(1, 100),
        'temperature': round(random.uniform(20, 30), 2),
        'timestamp': time.time()
    }

if __name__ == '__main__':
    topic = 'temperature_sensor_data'

    try:
        while True:
            data = generate_temperature_data()
            key = str(data['sensor_id'])
            producer.send(topic, key=key, value=data)
            producer.flush()
            print(f"Sent: {data}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping producer...")
    finally:
        producer.close()