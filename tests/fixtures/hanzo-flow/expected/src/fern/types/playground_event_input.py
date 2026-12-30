

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lfx_schema_content_block_content_block_input import LfxSchemaContentBlockContentBlockInput
from .playground_event_input_format_type import PlaygroundEventInputFormatType
from .playground_event_input_properties import PlaygroundEventInputProperties


class PlaygroundEventInput(UniversalBaseModel):
    properties: typing.Optional[PlaygroundEventInputProperties] = None
    sender_name: typing.Optional[str] = None
    content_blocks: typing.Optional[typing.List[LfxSchemaContentBlockContentBlockInput]] = None
    format_type: typing.Optional[PlaygroundEventInputFormatType] = None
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
