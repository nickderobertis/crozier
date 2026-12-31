

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RabbitMqCredentialsUpdate(UniversalBaseModel):
    """
    Partial RabbitMQ credentials for PATCH updates (RFC 7396 merge-patch).
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    RabbitMQ username.
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    RabbitMQ password.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
