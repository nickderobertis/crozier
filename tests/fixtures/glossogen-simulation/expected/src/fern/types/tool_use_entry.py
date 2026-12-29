

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ToolUseEntry(UniversalBaseModel):
    """
    A scenario-specific tool invocation with its result.

    Each entry represents one tool call made by an agent. The ``result``
    field is filled once the tool execution completes. ``timestamp``
    anchors to ``tool_call_invoked``; ``result_timestamp`` anchors to
    ``tool_result_received`` so the UI can render call and result at
    their true chronological positions. ``round_number`` is the round
    the call was issued in; ``result_round_number`` is the round the
    result was received in. They differ for tool calls that hang across
    a round boundary (e.g. ``read_notifications`` blocking until the
    next round's injection arrives).
    """

    message_id: str
    sender_agent_id: str
    tool_name: str
    call_id: str
    arguments: typing.Dict[str, typing.Any]
    result: typing.Optional[str] = None
    timestamp: dt.datetime
    result_timestamp: typing.Optional[dt.datetime] = None
    round_number: int
    result_round_number: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
