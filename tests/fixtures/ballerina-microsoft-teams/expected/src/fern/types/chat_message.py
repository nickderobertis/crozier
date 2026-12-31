

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .chat_message_attachment import ChatMessageAttachment
from .chat_message_channel_identity import ChatMessageChannelIdentity
from .chat_message_event_detail import ChatMessageEventDetail
from .chat_message_from import ChatMessageFrom
from .chat_message_history_item import ChatMessageHistoryItem
from .chat_message_importance import ChatMessageImportance
from .chat_message_mention import ChatMessageMention
from .chat_message_policy_violation import ChatMessagePolicyViolation
from .chat_message_reaction import ChatMessageReaction
from .chat_message_type import ChatMessageType
from .item_body import ItemBody


class ChatMessage(UniversalBaseModel):
    summary: typing.Optional[str] = pydantic.Field(default=None)
    """
    Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat
    """

    attachments: typing.Optional[typing.List[ChatMessageAttachment]] = pydantic.Field(default=None)
    """
    References to attached objects like files, tabs, meetings etc
    """

    last_edited_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastEditedDateTime"),
        pydantic.Field(
            alias="lastEditedDateTime",
            description="Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null",
        ),
    ] = None
    """
    Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null
    """

    last_modified_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModifiedDateTime"),
        pydantic.Field(
            alias="lastModifiedDateTime",
            description="Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed",
        ),
    ] = None
    """
    Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed
    """

    chat_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chatId"),
        pydantic.Field(
            alias="chatId", description="If the message was sent in a chat, represents the identity of the chat"
        ),
    ] = None
    """
    If the message was sent in a chat, represents the identity of the chat
    """

    importance: typing.Optional[ChatMessageImportance] = None
    reply_to_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="replyToId"),
        pydantic.Field(
            alias="replyToId",
            description="Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)",
        ),
    ] = None
    """
    Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject of the chat message, in plaintext
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(alias="createdDateTime", description="Timestamp of when the chat message was created"),
    ] = None
    """
    Timestamp of when the chat message was created
    """

    deleted_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedDateTime"),
        pydantic.Field(
            alias="deletedDateTime",
            description="Read-only. Timestamp at which the chat message was deleted, or null if not deleted",
        ),
    ] = None
    """
    Read-only. Timestamp at which the chat message was deleted, or null if not deleted
    """

    policy_violation: typing_extensions.Annotated[
        typing.Optional[ChatMessagePolicyViolation],
        FieldMetadata(alias="policyViolation"),
        pydantic.Field(
            alias="policyViolation",
            description="Defines the properties of a policy violation set by a data loss prevention (DLP) application",
        ),
    ] = None
    """
    Defines the properties of a policy violation set by a data loss prevention (DLP) application
    """

    body: typing.Optional[ItemBody] = None
    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    Locale of the chat message set by the client. Always set to en-us
    """

    channel_identity: typing_extensions.Annotated[
        typing.Optional[ChatMessageChannelIdentity],
        FieldMetadata(alias="channelIdentity"),
        pydantic.Field(
            alias="channelIdentity",
            description="If the message was sent in a channel, represents identity of the channel",
        ),
    ] = None
    """
    If the message was sent in a channel, represents identity of the channel
    """

    message_type: typing_extensions.Annotated[
        typing.Optional[ChatMessageType], FieldMetadata(alias="messageType"), pydantic.Field(alias="messageType")
    ] = None
    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(alias="webUrl", description="Read-only. Link to the message in Microsoft Teams"),
    ] = None
    """
    Read-only. Link to the message in Microsoft Teams
    """

    mentions: typing.Optional[typing.List[ChatMessageMention]] = pydantic.Field(default=None)
    """
    List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag
    """

    message_history: typing_extensions.Annotated[
        typing.Optional[typing.List[ChatMessageHistoryItem]],
        FieldMetadata(alias="messageHistory"),
        pydantic.Field(
            alias="messageHistory",
            description="List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message",
        ),
    ] = None
    """
    List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message
    """

    etag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Read-only. Version number of the chat message
    """

    from_: typing_extensions.Annotated[
        typing.Optional[ChatMessageFrom],
        FieldMetadata(alias="from"),
        pydantic.Field(
            alias="from", description="Details of the sender of the chat message. Can only be set during migration"
        ),
    ] = None
    """
    Details of the sender of the chat message. Can only be set during migration
    """

    reactions: typing.Optional[typing.List[ChatMessageReaction]] = pydantic.Field(default=None)
    """
    Reactions for this chat message (for example, Like)
    """

    event_detail: typing_extensions.Annotated[
        typing.Optional[ChatMessageEventDetail],
        FieldMetadata(alias="eventDetail"),
        pydantic.Field(
            alias="eventDetail",
            description="Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage",
        ),
    ] = None
    """
    Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
