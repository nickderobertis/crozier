

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NtpclientConfigResponse(UniversalBaseModel):
    enabled: bool
    server: str = pydantic.Field()
    """
    Can be either an IP or a Domain Name
    """

    port: float
    interval: float = pydantic.Field()
    """
    NTP Sync Interval in Milliseconds
    """

    timeout: float = pydantic.Field()
    """
    NTP Sync Timeout in Milliseconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
