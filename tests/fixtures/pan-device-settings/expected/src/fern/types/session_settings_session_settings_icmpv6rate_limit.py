

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SessionSettingsSessionSettingsIcmpv6RateLimit(UniversalBaseModel):
    """
    ICMPv6 rate limiting
    """

    bucket_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    ICMPv6 token bucket size
    """

    packet_rate: typing.Optional[int] = pydantic.Field(default=None)
    """
    ICMPv6 error packet pate (per second)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
