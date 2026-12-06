

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .download_part import DownloadPart
from .download_status import DownloadStatus
from .null_time import NullTime


class Download(UniversalBaseModel):
    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="$schema"),
        pydantic.Field(alias="$schema", description="A URL to the JSON Schema for this object."),
    ] = None
    """
    A URL to the JSON Schema for this object.
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    download_speed: typing_extensions.Annotated[
        int, FieldMetadata(alias="downloadSpeed"), pydantic.Field(alias="downloadSpeed")
    ]
    downloaded_bytes: typing_extensions.Annotated[
        int, FieldMetadata(alias="downloadedBytes"), pydantic.Field(alias="downloadedBytes")
    ]
    error: str
    finished_at: typing_extensions.Annotated[
        NullTime, FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ]
    id: int
    is_multi_part: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isMultiPart"), pydantic.Field(alias="isMultiPart")
    ]
    name: str
    part_count: typing_extensions.Annotated[int, FieldMetadata(alias="partCount"), pydantic.Field(alias="partCount")]
    part_length: typing_extensions.Annotated[int, FieldMetadata(alias="partLength"), pydantic.Field(alias="partLength")]
    parts: typing.List[DownloadPart]
    progress: float
    queue_number: typing_extensions.Annotated[
        int, FieldMetadata(alias="queueNumber"), pydantic.Field(alias="queueNumber")
    ]
    save_path: typing_extensions.Annotated[str, FieldMetadata(alias="savePath"), pydantic.Field(alias="savePath")]
    started_at: typing_extensions.Annotated[
        NullTime, FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ]
    status: DownloadStatus
    time_active: typing_extensions.Annotated[int, FieldMetadata(alias="timeActive"), pydantic.Field(alias="timeActive")]
    total_size: typing_extensions.Annotated[int, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize")]
    url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
