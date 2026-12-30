

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .filter import Filter


class Static(UniversalBaseModel):
    filtergroup: typing.Optional[typing.List[str]] = None
    filter: typing.Optional[Filter] = None
    name: typing.Optional[str] = None
    protocol: typing.Optional[str] = None
    address: typing.Optional[str] = None
    port: typing.Optional[int] = None
    xpath: typing.Optional[str] = None
    federated: typing.Optional[bool] = None
    iface: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
