

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_endpoint import BaseEndpoint
from .ip_entry import IpEntry


class EndPointIp(BaseEndpoint):
    value: typing.Optional[IpEntry] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
