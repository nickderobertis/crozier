

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chunk_out import ChunkOut
from .stream_event_automation_action import StreamEventAutomationAction
from .stream_event_mode import StreamEventMode
from .stream_event_tool_name import StreamEventToolName
from .stream_event_type import StreamEventType


class StreamEvent(UniversalBaseModel):
    """
    One SSE frame. Only the fields belonging to `type` are populated.

    Declared as a response model on the streaming endpoint purely so it lands in
    the OpenAPI schema; the endpoint returns a stream, not this object.
    """

    type: StreamEventType
    stage: typing.Optional[str] = pydantic.Field(default=None)
    """
    status only: retrieving | pricing | writing | reviewing.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    token only.
    """

    citation: typing.Optional[ChunkOut] = pydantic.Field(default=None)
    """
    citation only.
    """

    message_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    done only.
    """

    session_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    done only.
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    error only.
    """

    tool_call_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    tool_call only: echo back on the result.
    """

    tool_name: typing.Optional[StreamEventToolName] = pydantic.Field(default=None)
    """
    tool_call only.
    """

    mode: typing.Optional[StreamEventMode] = pydantic.Field(default=None)
    """
    tool_call only: how the model wants to see the page. `text` for the semantic outline (exact figures, current filters), `image` for a screenshot (layout), `both` for one round trip carrying each.
    """

    view_slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    saved_view only: identifies the saved table.
    """

    view_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    saved_view only: the table's heading, as stored.
    """

    automation_action: typing.Optional[StreamEventAutomationAction] = pydantic.Field(default=None)
    """
    automation only: which tool the agent used.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
