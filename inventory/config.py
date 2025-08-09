from decouple import config as decouple_config

REDIS_HOST = decouple_config("REDIS_HOST", default="")
REDIS_PASSWORD = decouple_config("REDIS_PASSWORD", default="")
REDIS_PORT = decouple_config("REDIS_PORT", default="")
