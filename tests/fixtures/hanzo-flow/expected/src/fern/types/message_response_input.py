

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lfx_schema_content_block_content_block_input import LfxSchemaContentBlockContentBlockInput
from .message_response_input_properties import MessageResponseInputProperties


class MessageResponseInput(UniversalBaseModel):
    id: typing.Optional[str] = None
    flow_id: typing.Optional[str] = None
    timestamp: typing.Optional[dt.datetime] = None
    sender: str
    sender_name: str
    session_id: str
    text: str
    files: typing.Optional[typing.List[str]] = None
    edit: bool
    duration: typing.Optional[float] = None
    properties: typing.Optional[MessageResponseInputProperties] = None
    category: typing.Optional[str] = None
    content_blocks: typing.Optional[typing.List[LfxSchemaContentBlockContentBlockInput]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
