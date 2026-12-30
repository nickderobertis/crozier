

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_block_output import ContentBlockOutput
from .message_response_output_properties import MessageResponseOutputProperties


class MessageResponseOutput(UniversalBaseModel):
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
    properties: typing.Optional[MessageResponseOutputProperties] = None
    category: typing.Optional[str] = None
    content_blocks: typing.Optional[typing.List[ContentBlockOutput]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
