

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_object_attachments_item import MessageObjectAttachmentsItem
from .message_object_content_item import MessageObjectContentItem
from .message_object_incomplete_details import MessageObjectIncompleteDetails
from .message_object_object import MessageObjectObject
from .message_object_role import MessageObjectRole
from .message_object_status import MessageObjectStatus
from .metadata import Metadata


class MessageObject(UniversalBaseModel):
    """
    Represents a message within a [thread](/docs/api-reference/threads).
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: MessageObjectObject = pydantic.Field()
    """
    The object type, which is always `thread.message`.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the message was created.
    """

    thread_id: str = pydantic.Field()
    """
    The [thread](/docs/api-reference/threads) ID that this message belongs to.
    """

    status: MessageObjectStatus = pydantic.Field()
    """
    The status of the message, which can be either `in_progress`, `incomplete`, or `completed`.
    """

    incomplete_details: typing.Optional[MessageObjectIncompleteDetails] = pydantic.Field(default=None)
    """
    On an incomplete message, details about why the message is incomplete.
    """

    completed_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the message was completed.
    """

    incomplete_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the message was marked as incomplete.
    """

    role: MessageObjectRole = pydantic.Field()
    """
    The entity that produced the message. One of `user` or `assistant`.
    """

    content: typing.List[MessageObjectContentItem] = pydantic.Field()
    """
    The content of the message in array of text and/or images.
    """

    assistant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    If applicable, the ID of the [assistant](/docs/api-reference/assistants) that authored this message.
    """

    run_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the [run](/docs/api-reference/runs) associated with the creation of this message. Value is `null` when messages are created manually using the create message or create thread endpoints.
    """

    attachments: typing.Optional[typing.List[MessageObjectAttachmentsItem]] = pydantic.Field(default=None)
    """
    A list of files attached to the message, and the tools they were added to.
    """

    metadata: typing.Optional[Metadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
