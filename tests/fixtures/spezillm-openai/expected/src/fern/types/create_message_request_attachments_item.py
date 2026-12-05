

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_message_request_attachments_item_tools_item import CreateMessageRequestAttachmentsItemToolsItem


class CreateMessageRequestAttachmentsItem(UniversalBaseModel):
    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the file to attach to the message.
    """

    tools: typing.Optional[typing.List[CreateMessageRequestAttachmentsItemToolsItem]] = pydantic.Field(default=None)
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
