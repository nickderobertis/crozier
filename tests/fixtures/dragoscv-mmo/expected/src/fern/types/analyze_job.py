

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyze_category import AnalyzeCategory
from .analyze_options import AnalyzeOptions


class AnalyzeJob(UniversalBaseModel):
    id: str
    request_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="requestId"), pydantic.Field(alias="requestId")
    ] = None
    batch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batchId"), pydantic.Field(alias="batchId")
    ] = None
    batch_label: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batchLabel"), pydantic.Field(alias="batchLabel")
    ] = None
    category: typing.Optional[AnalyzeCategory] = None
    track_id: typing_extensions.Annotated[int, FieldMetadata(alias="trackId"), pydantic.Field(alias="trackId")]
    path: str
    options: typing.Optional[AnalyzeOptions] = None
    enqueued_at: typing_extensions.Annotated[
        float, FieldMetadata(alias="enqueuedAt"), pydantic.Field(alias="enqueuedAt")
    ]
    started_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None
    progress: typing.Optional[float] = None
    stage: str = pydantic.Field()
    """
    One of queued, dsp, fp, stems, done, error, canceled.
    """

    message: typing.Optional[str] = None
    state: typing.Optional[str] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
