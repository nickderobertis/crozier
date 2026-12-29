

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_block_output import ContentBlockOutput
from .message_read_properties import MessageReadProperties


class MessageRead(UniversalBaseModel):
    timestamp: typing.Optional[dt.datetime] = None
    sender: str
    sender_name: str
    session_id: str
    text: str
    files: typing.Optional[typing.List[str]] = None
    error: typing.Optional[bool] = None
    edit: typing.Optional[bool] = None
    properties: typing.Optional[MessageReadProperties] = None
    category: typing.Optional[str] = None
    content_blocks: typing.Optional[typing.List[ContentBlockOutput]] = None
    id: str
    flow_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
