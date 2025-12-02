from pydantic import NatsDsn


class Settings:
    NATS_URL: NatsDsn = 'nats://nats:4222'


settings = Settings()
