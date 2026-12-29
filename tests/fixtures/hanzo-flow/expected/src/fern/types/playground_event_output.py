

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_block_output import ContentBlockOutput
from .playground_event_output_format_type import PlaygroundEventOutputFormatType
from .playground_event_output_properties import PlaygroundEventOutputProperties


class PlaygroundEventOutput(UniversalBaseModel):
    properties: typing.Optional[PlaygroundEventOutputProperties] = None
    sender_name: typing.Optional[str] = None
    content_blocks: typing.Optional[typing.List[ContentBlockOutput]] = None
    format_type: typing.Optional[PlaygroundEventOutputFormatType] = None
    files: typing.Optional[typing.List[str]] = None
    text: typing.Optional[str] = None
    timestamp: typing.Optional[str] = None
    id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
