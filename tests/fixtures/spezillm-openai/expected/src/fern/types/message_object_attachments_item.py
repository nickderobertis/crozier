

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_object_attachments_item_tools_item import MessageObjectAttachmentsItemToolsItem


class MessageObjectAttachmentsItem(UniversalBaseModel):
    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the file to attach to the message.
    """

    tools: typing.Optional[typing.List[MessageObjectAttachmentsItemToolsItem]] = pydantic.Field(default=None)
    """
    The tools to add this file to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
