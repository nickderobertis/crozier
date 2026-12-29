

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Announce(UniversalBaseModel):
    enable: typing.Optional[bool] = None
    uid: typing.Optional[str] = None
    group: typing.Optional[str] = None
    port: typing.Optional[int] = None
    interval: typing.Optional[int] = None
    ip: typing.Optional[str] = None
    svctype: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
