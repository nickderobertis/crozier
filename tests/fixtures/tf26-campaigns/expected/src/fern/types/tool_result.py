

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_payload import CapturePayload
from .tool_result_name import ToolResultName


class ToolResult(UniversalBaseModel):
    """
    What the browser sent back after looking at the page.

    One tool, `look_at_page`, taking a mode: `text` for the semantic outline,
    `image` for a screenshot, `both` for one round trip carrying each. Two separate
    tools made the agent commit before it knew which it needed, then cost a second
    exchange whenever it guessed wrong.

    `text` and `image` are populated according to the mode asked for, so a `both`
    call comes back with each. `text` is finished markdown and belongs in a text
    block; `image` is base64 and must become an image content block -- see
    `_human_content` in `api/agent.py`.
    """

    id: typing.Optional[str] = None
    name: typing.Optional[ToolResultName] = None
    text: typing.Optional[str] = None
    image: typing.Optional[CapturePayload] = None
    label: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
