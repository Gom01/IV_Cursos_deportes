# Logs and configuration

## Logging library
This tool will write all the necessary informations to the standard output when an error or something happens. 
In my case, the logs will be used to explain the key events, for example when the desnivel is calculated, when there is an error, when the red is created, when a recorrido is refused.

The levels in my project:
- DEBUG: Distance and desnivel calulated
- INFO: Creation of the red
- WARNING: Distant server doesn't respond
- ERROR: Refused tramo or recorrido

### Requirements:
- Works with Python (3.14-3.16) and my container
- Should still be maintained (less than one year ago)
- Has level of information (INFO, ERROR...) which is configurable
- the loggers should be independent
- Can show the date and the level of each message, so that I can read the logs

### Criterion
- Measure of the time it takes to run a small program (20 runs, the fastest is the best). If the results overlap (mean ± standard deviation), I will take the one with the lowest standard deviation (regularity)

### Found tools:
https://github.com/vinta/awesome-python#logging
https://www.libhunt.com/l/python/topic/logging

- logging: https://docs.python.org/fr/3/howto/logging.html
- structlog: https://www.structlog.org/en/stable/
- logbook: https://logbook.readthedocs.io/en/stable/

### Testing:
I will create a small file which creates tramos and a red, and then calculates the distance and desnivel of 1000 recorridos. I chose 1000 because one request of the user could compare many recorridos before finding the right one. It is an estimation for now.
Each recorrido gives two DEBUG messages (distance and desnivel), and the red gives one INFO message. So I will get arround 2001 logs on my laptop (DEBUG) and only one for the server (INFO). So, I will measure with DEBUG, to see which tools is the fastest

### Result (29.12.2026)
Measured with hyperfine (3 warmup runs, 20 runs)

Mean ± standard deviation:
- without logs: 126.3 ms ± 12.4
- logging: 259.7 ms ± 23.3
- Logbook: 419.9 ms ± 33.9
- structlog: 589.7 ms ± 28.0

![Logging library results](../img/logging_library.png)

### Choice
Based on the results we see that logging is the fastest tool and by far (only 259.7ms). So I will take this one as my logging library. 


## Configuration
In my project, I will have a .env file which will contain the level of the logs and the address of the settings server. So I need a tool which is able to read it.

### Requirements:
- It can read the environment variables, and also the .env file
- If a variable is in both, the environment variable is used
- The tool should be able to use default value if the variable is missing
- Works with Python (3.14-3.16) and my container
- Should still be maintained (less than one year ago)

### Criterion
- Measure of the time it takes to run a small program which reads the variables (20 runs, the fastest is the best). If the results overlap, I use the same rule as for the logs.

### Found tools:
https://github.com/vinta/awesome-python#configuration-files
https://www.libhunt.com/l/python/topic/configuration

Based on these sources, I will keep these tools:
- os.environ (with uv): https://docs.python.org/3/library/os.html#os.environ
- python-dotenv: https://pypi.org/project/python-dotenv/
- environs: https://pypi.org/project/environs/
- pydantic-settings: https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/
- django-environ: https://django-environ.readthedocs.io/en/latest/
- parse_it: https://pypi.org/project/parse-it/

### Testing:
I will create this .env file, and then a small program which reads the two variables with each tool:

```
LOG_LEVEL=DEBUG
SERVER_ADDRESS=localhost:2379
```

I will launch all the programs with `uv run`, because os.environ needs it ro read the .env.

### Result (29.12.2026)
Measured with hyperfine (3 warmup runs, 20 runs)

Mean ± standard deviation:
- os.environ (with uv): 26.0 ms ± 3.0
- python-dotenv: 116.1 ms ± 7.8
- django-environ: 145.2 ms ± 13.8
- environs: 255.2 ms ± 43.0
- parse_it: 337.1 ms ± 18.6
- pydantic-settings: 619.1 ms ± 83.8

![Configuration results](../img/configuration.png)

### Choice
Based on this results we can see that os.environ is a lot faster than the other tools (26ms). So I will choose it for my project.


## Settings server
I want to be able to change the level of the logs on a server. My code will read the configuration from this server. If it is not reachable, my code will use the environment variable, and then the default value.

### Requirements:
- It should be free, opensource, and can run locally
- Works with Python (3.14-3.16) and my container
- The client should still be maintained (less than one year ago)
- The client should have a maximal of waiting, so I'm not stuck, if the server doesn't respond
- Works without asynchronization, because my project will only read the settings once.

### Criterion
- Measure of the time it takes to run a small program which reads the level of the logs from the server (20 runs, the fastest is the best). If the results overlap, I will take the one with the lowest standard deviation.


### Found tools:
https://github.com/awesome-foss/awesome-sysadmin#service-discovery

Based on these sources, I will keep these tools:
- ZooKeeper, with kazoo: https://pypi.org/project/kazoo/
- etcd, with etcd3gw: https://pypi.org/project/etcd3gw/

### Testing:
I will run each server in a container, and write a small program which reads the level with each client.

First, I start the two servers:
- ZooKeeper (https://hub.docker.com/_/zookeeper)
- etcd (https://etcd.io/docs/v3.6/op-guide/container/)

```bash
docker run -d --name zookeeper -p 2181:2181 zookeeper

docker run -d --name etcd -p 2379:2379 gcr.io/etcd-development/etcd:v3.7.5 \
  /usr/local/bin/etcd \
  --listen-client-urls http://0.0.0.0:2379 \
  --advertise-client-urls http://localhost:2379
```

Then, I store the level of the logs on each server, as a key and a value:
- ZooKeeper: https://zookeeper.apache.org/doc/r3.10.0/admin-ops/cli/
- etcd: https://etcd.io/docs/v3.6/dev-guide/interacting_v3/

```bash
docker exec zookeeper zkCli.sh create /log_level DEBUG
docker exec etcd /usr/local/bin/etcdctl put log_level DEBUG
```

### Result (29.12.2026)
Measured with hyperfine (3 warmup runs, 20 runs)

Mean ± standard deviation:
- ZooKeeper, with kazoo: 243.9 ms ± 24.1
- etcd, with etcd3gw: 690.9 ms ± 128.9

![Settings server results](../img/server_settings.png)

### Choice
I choose ZooKeeper with kazoo, because it is the fastest (243.9 ms against 690.9 ms).