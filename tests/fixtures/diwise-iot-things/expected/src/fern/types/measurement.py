

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Measurement(UniversalBaseModel):
    id: typing.Optional[str] = None
    urn: typing.Optional[str] = None
    vb: typing.Optional[bool] = None
    vs: typing.Optional[str] = None
    v: typing.Optional[float] = None
    unit: typing.Optional[str] = None
    timestamp: dt.datetime
    source: typing.Optional[str] = None
    ref: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
