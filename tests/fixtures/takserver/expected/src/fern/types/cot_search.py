

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cot_search_status import CotSearchStatus


class CotSearch(UniversalBaseModel):
    status: typing.Optional[CotSearchStatus] = None
    id: typing.Optional[str] = None
    message: typing.Optional[str] = None
    bytes_sent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bytesSent"), pydantic.Field(alias="bytesSent")
    ] = None
    count: typing.Optional[int] = None
    timestamp: typing.Optional[dt.datetime] = None
    active: typing.Optional[bool] = None
    tag: typing.Optional[int] = None
    status_timestamps: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, dt.datetime]],
        FieldMetadata(alias="statusTimestamps"),
        pydantic.Field(alias="statusTimestamps"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
