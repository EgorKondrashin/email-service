import logging

from faststream.nats import NatsRouter

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s',
)

logger = logging.getLogger(__name__)


router = NatsRouter()


@router.subscriber('user_registered')
async def send_welcome_email(
    email: str,
) -> None:
    logger.info('Производим отправку приветственного сообщения на почту %s', email)
