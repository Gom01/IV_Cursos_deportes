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

### Criterion
- Measure of the time it takes to run a small program (20 runs, the fastest is the best). If the results overlap (mean ± standard deviation), I will take the one with the lowest standard deviation (regularity)

### Found tools:
https://github.com/vinta/awesome-python#logging
https://www.libhunt.com/l/python/topic/logging

Based on these sources, some tools cannot pass because, for example, they don't have a level of error (Eliot), have only one global logger (Loguru), are not maintained (pygogo, aiologger), or are not complete, only tools around logging (colorlog, asgi-correlation-id, Sentry...).

- logging: https://docs.python.org/fr/3/howto/logging.html
- structlog: https://www.structlog.org/en/stable/
- logfire: https://github.com/pydantic/logfire
- logbook: https://logbook.readthedocs.io/en/stable/

### Testing:
I will create a small file which creates tramos and a red, and then calculates the distance and desnivel of 1000 recorridos. I chose 1000 because one request of the user could compare many recorridos before finding the right one. It is an estimation for now.
Each recorrido gives two DEBUG messages (distance and desnivel), and the red gives one INFO message. So I will get arround 2001 logs on my laptop (DEBUG) and only one for the server (INFO). So, I will measure with INFO, because it is the level of the server.

### Result
...
### Choice
...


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

Some tools were removed because they are too old (python-decouple, classyconf, django-dotenv), don't read the .env (environ-config), don't announce support for Python 3.15 (dynaconf), or are made for another use (configparser, hydra-core).

Based on these sources, I will keep these tools:
- os.environ (with uv): https://docs.python.org/3/library/os.html#os.environ
- python-dotenv: https://pypi.org/project/python-dotenv/
- environs: https://pypi.org/project/environs/
- pydantic-settings: https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/
- django-environ: https://django-environ.readthedocs.io/en/latest/
- parse_it: https://pypi.org/project/parse-it/

### Testing:
I will create a .env file which contains some variables, and then a small program which reads them with each tool. I will choose the tool that is the fastest.

### Result
...
### Choice
...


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
I will run each server in a container, and write a small program which reads the level with each client and I will choose the server of the fastest client.

### Result
...
### Choice
...
