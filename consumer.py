from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'temperature_sensor_data',
    bootstrap_servers=['kafka:9092'],
    api_version=(3, 8, 0),
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='temperature_sensor_consumer_group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8')),
    key_deserializer=lambda x: x.decode('utf-8') if x else None
)

if __name__ == '__main__':
    print("Starting consumer...")
    try:
        for message in consumer:
            print(f"Key: {message.key}, Value: {message.value}")
    except KeyboardInterrupt:
        print("Stopping consumer...")
    finally:
        consumer.close()