from parse_it import ParseIt

parser = ParseIt(config_type_priority=["env_vars", "env"], none_values=set())

level = parser.read_configuration_variable("LOG_LEVEL", default_value="INFO")
print(f"LOG_LEVEL: {level}")
address = parser.read_configuration_variable("SERVER_ADDRESS", default_value="")
print(f"SERVER_ADDRESS: {address}")