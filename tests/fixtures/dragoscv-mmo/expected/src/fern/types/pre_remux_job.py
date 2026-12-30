

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pre_remux_job_status import PreRemuxJobStatus


class PreRemuxJob(UniversalBaseModel):
    file_id: typing_extensions.Annotated[str, FieldMetadata(alias="fileId"), pydantic.Field(alias="fileId")]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="sourcePath"), pydantic.Field(alias="sourcePath")]
    sidecar_path: typing_extensions.Annotated[
        str, FieldMetadata(alias="sidecarPath"), pydantic.Field(alias="sidecarPath")
    ]
    status: PreRemuxJobStatus
    progress: float
    duration_sec: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ] = None
    error: typing.Optional[str] = None
    enqueued_at: typing_extensions.Annotated[int, FieldMetadata(alias="enqueuedAt"), pydantic.Field(alias="enqueuedAt")]
    started_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
