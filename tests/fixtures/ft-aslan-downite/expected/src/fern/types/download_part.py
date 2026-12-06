

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .null_time import NullTime


class DownloadPart(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    downloaded_bytes: typing_extensions.Annotated[
        int, FieldMetadata(alias="downloadedBytes"), pydantic.Field(alias="downloadedBytes")
    ]
    end_byte_index: typing_extensions.Annotated[
        int, FieldMetadata(alias="endByteIndex"), pydantic.Field(alias="endByteIndex")
    ]
    error: str
    finished_at: typing_extensions.Annotated[
        NullTime, FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ]
    part_index: typing_extensions.Annotated[int, FieldMetadata(alias="partIndex"), pydantic.Field(alias="partIndex")]
    part_length: typing_extensions.Annotated[int, FieldMetadata(alias="partLength"), pydantic.Field(alias="partLength")]
    progress: float
    start_byte_index: typing_extensions.Annotated[
        int, FieldMetadata(alias="startByteIndex"), pydantic.Field(alias="startByteIndex")
    ]
    started_at: typing_extensions.Annotated[
        NullTime, FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ]
    status: str
    time_active: typing_extensions.Annotated[int, FieldMetadata(alias="timeActive"), pydantic.Field(alias="timeActive")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
