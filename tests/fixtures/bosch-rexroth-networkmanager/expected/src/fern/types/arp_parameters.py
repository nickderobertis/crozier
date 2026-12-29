

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ArpParameters(UniversalBaseModel):
    """
    Parameters for arp task
    """

    addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Addresses or address ranges to do arp requests
    """

    interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Seconds between sending arp requests
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of arp messages per request
    """

    timeout: typing.Optional[int] = pydantic.Field(default=None)
    """
    Timeout in seconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
