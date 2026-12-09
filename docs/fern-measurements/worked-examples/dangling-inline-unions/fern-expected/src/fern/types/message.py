

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_attachment import MessageAttachment
from .message_content import MessageContent


class Message(UniversalBaseModel):
    role: str
    content: typing.Optional[MessageContent] = None
    attachment: typing.Optional[MessageAttachment] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
