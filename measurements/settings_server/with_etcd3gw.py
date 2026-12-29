from etcd3gw.client import Etcd3Client

client = Etcd3Client(host="localhost", port=2379, timeout=2)
values = client.get("log_level")
print(f"LOG_LEVEL: {values[0].decode()}")