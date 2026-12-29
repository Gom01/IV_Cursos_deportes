from kazoo.client import KazooClient

client = KazooClient(hosts="localhost:2181")
client.start(timeout=2)
value, stat = client.get("/log_level")
print(f"LOG_LEVEL: {value.decode()}")
client.stop()