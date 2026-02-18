# pip install azure-eventhub
from azure.eventhub import EventHubProducerClient, EventData
import random
import time
import json

# Replace the placeholders with your Event Hubs connection string and event hub name
CONNECTION_STR = ''
EVENTHUB_NAME = ''

# Create a producer client to send messages to the event hub
producer = EventHubProducerClient.from_connection_string(conn_str=CONNECTION_STR, eventhub_name=EVENTHUB_NAME)

def generate_fake_temperature():
    """Simulate a fake temperature reading."""
    return round(random.uniform(24.0, 26.0), 2)

try:
    # Continuously generate and send fake temperature readings
    while True:
        # Create a batch.
        event_data_batch = producer.create_batch()
        
        # Generate a fake temperature reading
        temperature = generate_fake_temperature()
        
        # Format the message as JSON
        message = json.dumps({"temperature": temperature})
        
        # Add the JSON-formatted message to the batch
        event_data_batch.add(EventData(message))
        
        # Send the batch of events to the event hub
        producer.send_batch(event_data_batch)
        
        print(f"Sent: {message}")
        
        # Wait for a bit before sending the next reading
        time.sleep(10)  # Adjust the sleep time as needed
except KeyboardInterrupt:
    print("Stopped by the user")
except Exception as e:
    print(f"Error: {e}")
finally:
    # Close the producer
    producer.close()