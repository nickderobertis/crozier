

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyze_job import AnalyzeJob
from .analyzer_status_completed_item import AnalyzerStatusCompletedItem
from .lane_status import LaneStatus
from .queued_job import QueuedJob


class AnalyzerStatus(UniversalBaseModel):
    current: typing.Optional[AnalyzeJob] = None
    queue: typing.List[QueuedJob]
    completed: typing.List[AnalyzerStatusCompletedItem]
    lanes: typing.List[LaneStatus]
    paused: bool
    any_paused: typing_extensions.Annotated[bool, FieldMetadata(alias="anyPaused"), pydantic.Field(alias="anyPaused")]
    finished_since: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="finishedSince"),
        pydantic.Field(alias="finishedSince", description="Present only when `since` was given."),
    ] = None
    """
    Present only when `since` was given.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
