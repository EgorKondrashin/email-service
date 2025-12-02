from faststream import FastStream

from src.fast_stream.broker import broker
from src.fast_stream.email_notification import router as user_router

app = FastStream(
    broker,
)


broker.include_router(user_router)
