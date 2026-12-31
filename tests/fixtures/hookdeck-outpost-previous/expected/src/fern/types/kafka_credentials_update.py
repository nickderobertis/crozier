

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KafkaCredentialsUpdate(UniversalBaseModel):
    """
    Partial Kafka credentials for PATCH updates (RFC 7396 merge-patch).
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    SASL username for authentication.
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    SASL password for authentication.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
