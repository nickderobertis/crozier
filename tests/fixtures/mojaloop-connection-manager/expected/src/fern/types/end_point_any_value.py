

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .ip_entry import IpEntry
from .url_entry import UrlEntry


class EndPointAnyValue(IpEntry, UrlEntry):
    """
    It's *either* {url} OR {address and ports}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
