

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .document_list import DocumentList
from .message_posted_by import MessagePostedBy


class Message(UniversalBaseModel):
    """
    A customer- or merchant-posted message for the dispute.
    """

    posted_by: typing.Optional[MessagePostedBy] = pydantic.Field(default=None)
    """
    Indicates whether the customer, merchant, or dispute arbiter posted the message.
    """

    time_posted: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the message was posted, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The message text.
    """

    documents: typing.Optional[DocumentList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
