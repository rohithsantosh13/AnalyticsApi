from decouple import config as decouple_config

DATABASE_URL = decouple_config("DATABASE_URL", default="")
USER = decouple_config("POSTGRES_USER", default="")
PASSWORD = decouple_config("POSTGRES_PASSWORD", default="")
DB = decouple_config("POSTGRES_DB", default="")
PORT = decouple_config("PORT", default="")


DB_TIMEZONE = decouple_config("DB_TIMEZONE", default="EST")

# print("DATABASE_URL", DATABASE_URL)
# print("USER", USER)
# print("PASSWORD", PASSWORD)
# print("DB", DB)
# print("PORT", PORT)