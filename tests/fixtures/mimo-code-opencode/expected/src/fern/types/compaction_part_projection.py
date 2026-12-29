

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .compaction_part_projection_compacted_tool_calls_item import CompactionPartProjectionCompactedToolCallsItem
from .compaction_part_projection_trigger import CompactionPartProjectionTrigger


class CompactionPartProjection(UniversalBaseModel):
    version: float
    summary_message_id: str
    summary: str
    manifest: typing.Optional[str] = None
    trigger: CompactionPartProjectionTrigger
    tail_start_id: typing.Optional[str] = None
    tail_end_id: typing.Optional[str] = None
    compacted_tool_calls: typing.Optional[typing.List[CompactionPartProjectionCompactedToolCallsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
