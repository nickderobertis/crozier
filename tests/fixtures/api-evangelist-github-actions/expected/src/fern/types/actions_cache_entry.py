

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ActionsCacheEntry(UniversalBaseModel):
    id: typing.Optional[int] = None
    ref: typing.Optional[str] = None
    key: typing.Optional[str] = None
    version: typing.Optional[str] = None
    last_accessed_at: typing.Optional[dt.datetime] = None
    created_at: typing.Optional[dt.datetime] = None
    size_in_bytes: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
