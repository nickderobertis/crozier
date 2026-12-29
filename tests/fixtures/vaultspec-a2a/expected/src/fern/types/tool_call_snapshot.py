

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tool_call_location import ToolCallLocation
from .tool_call_snapshot_content_item import ToolCallSnapshotContentItem
from .tool_call_status import ToolCallStatus
from .tool_kind import ToolKind


class ToolCallSnapshot(UniversalBaseModel):
    """
    Fully materialized tool call (all incremental updates merged).
    """

    tool_call_id: str
    title: str
    kind: ToolKind
    status: ToolCallStatus
    locations: typing.Optional[typing.List[ToolCallLocation]] = None
    content: typing.Optional[typing.List[ToolCallSnapshotContentItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
