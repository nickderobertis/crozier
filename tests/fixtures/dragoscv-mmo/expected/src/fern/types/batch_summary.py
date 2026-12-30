

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyze_category import AnalyzeCategory
from .batch_summary_state import BatchSummaryState


class BatchSummary(UniversalBaseModel):
    batch_id: typing_extensions.Annotated[str, FieldMetadata(alias="batchId"), pydantic.Field(alias="batchId")]
    label: str
    total: int
    tracks: int
    tracks_finished: typing_extensions.Annotated[
        int, FieldMetadata(alias="tracksFinished"), pydantic.Field(alias="tracksFinished")
    ]
    queued: int
    running: int
    done: int
    errored: int
    canceled: int
    finished: int
    progress: float
    state: BatchSummaryState
    categories: typing.List[AnalyzeCategory]
    enqueued_at: typing_extensions.Annotated[
        float, FieldMetadata(alias="enqueuedAt"), pydantic.Field(alias="enqueuedAt")
    ]
    started_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None
    lanes: typing.List[typing.Dict[str, typing.Any]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
