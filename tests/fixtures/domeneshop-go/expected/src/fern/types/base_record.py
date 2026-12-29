

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BaseRecord(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of DNS record
    """

    host: str = pydantic.Field()
    """
    The host/subdomain the DNS record applies to
    """

    ttl: typing.Optional[int] = pydantic.Field(default=None)
    """
    TTL of DNS record in seconds. Must be a multiple of 60.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
