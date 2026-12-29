

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_message_notification_message_recipient_type import (
    AssistantApiCoreTypesMessageNotificationMessageRecipientType,
)
from .assistant_api_core_types_message_notification_notification_entry import (
    AssistantApiCoreTypesMessageNotificationNotificationEntry,
)
from .assistant_api_core_types_message_notification_person import AssistantApiCoreTypesMessageNotificationPerson


class AssistantApiCoreTypesMessageNotification(UniversalBaseModel):
    """
    LINT.IfChange(ungoverned_message_notification) This proto captures the contents of a messaging app notification that is typically part of a conversation thread. Next Id: 21
    """

    app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appName"),
        pydantic.Field(alias="appName", description="App name of the message notification, e.g. Hangouts."),
    ] = None
    """
    App name of the message notification, e.g. Hangouts.
    """

    bundle_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bundleId"),
        pydantic.Field(alias="bundleId", description="The key used to group this notification into a cluster."),
    ] = None
    """
    The key used to group this notification into a cluster.
    """

    data_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataUri"),
        pydantic.Field(alias="dataUri", description="Uri for the attachment (image, audio, video etc.)."),
    ] = None
    """
    Uri for the attachment (image, audio, video etc.).
    """

    group_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupName"),
        pydantic.Field(
            alias="groupName",
            description="Name of the group associated with the message notification. This field is set iff this is a group message.",
        ),
    ] = None
    """
    Name of the group associated with the message notification. This field is set iff this is a group message.
    """

    grouping_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupingKey"),
        pydantic.Field(
            alias="groupingKey",
            description="The group key of a proactive notification. Details in assistant.api.client_op.NotificationArgs.grouping_key.",
        ),
    ] = None
    """
    The group key of a proactive notification. Details in assistant.api.client_op.NotificationArgs.grouping_key.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    Index of the message notification.
    """

    mark_as_read_action_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="markAsReadActionAvailable"),
        pydantic.Field(
            alias="markAsReadActionAvailable",
            description="Boolean indicating if the mark_as_read action is available for this message.",
        ),
    ] = None
    """
    Boolean indicating if the mark_as_read action is available for this message.
    """

    message_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="messageLength"),
        pydantic.Field(
            alias="messageLength",
            description="Length of the message/notification content in characters. Note: We can't send the full content because of privacy restriction, preventing sending client content to our backends. Concatenated message_length of all notification_entries.",
        ),
    ] = None
    """
    Length of the message/notification content in characters. Note: We can't send the full content because of privacy restriction, preventing sending client content to our backends. Concatenated message_length of all notification_entries.
    """

    message_recipient_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesMessageNotificationMessageRecipientType],
        FieldMetadata(alias="messageRecipientType"),
        pydantic.Field(alias="messageRecipientType"),
    ] = None
    message_word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="messageWordCount"),
        pydantic.Field(alias="messageWordCount", description="Word count of the message"),
    ] = None
    """
    Word count of the message
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType", description="Mime type of the data_uri. e.g. 'audio/wav', 'video/mp4', 'image/png'."
        ),
    ] = None
    """
    Mime type of the data_uri. e.g. 'audio/wav', 'video/mp4', 'image/png'.
    """

    notification_entries: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCoreTypesMessageNotificationNotificationEntry]],
        FieldMetadata(alias="notificationEntries"),
        pydantic.Field(alias="notificationEntries"),
    ] = None
    notification_icon_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="notificationIconKey"),
        pydantic.Field(alias="notificationIconKey", description="On-device cache key for notification icon."),
    ] = None
    """
    On-device cache key for notification icon.
    """

    notification_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="notificationKey"),
        pydantic.Field(
            alias="notificationKey",
            description="String key of the notification. It is the key from original StatusBarNotification received from Android OS. It is used to identify the original notification to send a reply.",
        ),
    ] = None
    """
    String key of the notification. It is the key from original StatusBarNotification received from Android OS. It is used to identify the original notification to send a reply.
    """

    opaque_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="opaqueToken"),
        pydantic.Field(
            alias="opaqueToken",
            description="The opaque_token of a proactive notification. Details in assistant.api.client_op.NotificationArgs.opaque_token.",
        ),
    ] = None
    """
    The opaque_token of a proactive notification. Details in assistant.api.client_op.NotificationArgs.opaque_token.
    """

    package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packageName"),
        pydantic.Field(
            alias="packageName", description='App pkg of the message notification, e.g. "com.google.android.talk".'
        ),
    ] = None
    """
    App pkg of the message notification, e.g. "com.google.android.talk".
    """

    post_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postTime"),
        pydantic.Field(alias="postTime", description="Timestamp of the last notification's post time."),
    ] = None
    """
    Timestamp of the last notification's post time.
    """

    reply_action_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="replyActionAvailable"),
        pydantic.Field(
            alias="replyActionAvailable",
            description="Boolean indicating if the reply action is available for this message.",
        ),
    ] = None
    """
    Boolean indicating if the reply action is available for this message.
    """

    sender: typing.Optional[AssistantApiCoreTypesMessageNotificationPerson] = None
    sender_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="senderName"),
        pydantic.Field(
            alias="senderName",
            description="Sender's name of the message notification, e.g. Elsa. Last sender name in case of a group conversation.",
        ),
    ] = None
    """
    Sender's name of the message notification, e.g. Elsa. Last sender name in case of a group conversation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
