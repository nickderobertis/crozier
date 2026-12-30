

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyze_category import AnalyzeCategory
from .analyze_job import AnalyzeJob
from .queued_job import QueuedJob


class LaneStatus(UniversalBaseModel):
    category: AnalyzeCategory
    paused: bool
    current: typing.Optional[AnalyzeJob] = None
    queue: typing.List[QueuedJob]
    queue_depth: typing_extensions.Annotated[int, FieldMetadata(alias="queueDepth"), pydantic.Field(alias="queueDepth")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
