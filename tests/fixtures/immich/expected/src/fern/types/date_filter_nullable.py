

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DateFilterNullable(UniversalBaseModel):
    eq: typing.Optional[dt.datetime] = None
    gt: typing.Optional[dt.datetime] = None
    gte: typing.Optional[dt.datetime] = None
    lt: typing.Optional[dt.datetime] = None
    lte: typing.Optional[dt.datetime] = None
    ne: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
