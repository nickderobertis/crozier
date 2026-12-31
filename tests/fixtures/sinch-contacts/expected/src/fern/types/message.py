

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .message_status import MessageStatus


class Message(MessageStatus):
    to: str = pydantic.Field()
    """
    The unique ID of the contact.
    """

    from_: typing_extensions.Annotated[
        str, FieldMetadata(alias="from"), pydantic.Field(alias="from", description="The sender's phone number.")
    ]
    """
    The sender's phone number.
    """

    content: str = pydantic.Field()
    """
    The text content of the message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
