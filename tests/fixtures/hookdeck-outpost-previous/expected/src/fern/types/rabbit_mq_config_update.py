

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rabbit_mq_config_update_tls import RabbitMqConfigUpdateTls


class RabbitMqConfigUpdate(UniversalBaseModel):
    """
    Partial RabbitMQ config for PATCH updates (RFC 7396 merge-patch).
    """

    server_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    RabbitMQ server address (host:port).
    """

    exchange: typing.Optional[str] = pydantic.Field(default=None)
    """
    The exchange to publish messages to.
    """

    tls: typing.Optional[RabbitMqConfigUpdateTls] = pydantic.Field(default=None)
    """
    Whether to use TLS connection (amqps).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
