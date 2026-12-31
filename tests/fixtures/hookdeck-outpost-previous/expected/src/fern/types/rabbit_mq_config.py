

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rabbit_mq_config_tls import RabbitMqConfigTls


class RabbitMqConfig(UniversalBaseModel):
    server_url: str = pydantic.Field()
    """
    RabbitMQ server address (host:port).
    """

    exchange: str = pydantic.Field()
    """
    The exchange to publish messages to.
    """

    tls: typing.Optional[RabbitMqConfigTls] = pydantic.Field(default=None)
    """
    Whether to use TLS connection (amqps). Defaults to "false".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
