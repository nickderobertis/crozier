

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_message_notification_person import AssistantApiCoreTypesMessageNotificationPerson


class AssistantApiCoreTypesMessageNotificationNotificationEntry(UniversalBaseModel):
    """
    Structure of each notification in the MessageNotification Bundle. Attribute sender_name could be different in case of group messages. Next Id: 8
    """

    char_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="charCount"),
        pydantic.Field(alias="charCount", description="Count of characters in the message body in the notification."),
    ] = None
    """
    Count of characters in the message body in the notification.
    """

    data_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataUri"),
        pydantic.Field(alias="dataUri", description="Uri for the attachment (image, audio, video etc.)."),
    ] = None
    """
    Uri for the attachment (image, audio, video etc.).
    """

    message_body: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="messageBody"),
        pydantic.Field(
            alias="messageBody",
            description="Note that this is not present in production traffic. Content of the message body in the notification.",
        ),
    ] = None
    """
    Note that this is not present in production traffic. Content of the message body in the notification.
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

    post_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postTime"),
        pydantic.Field(alias="postTime", description="Timestamp of the notification's post time."),
    ] = None
    """
    Timestamp of the notification's post time.
    """

    sender: typing.Optional[AssistantApiCoreTypesMessageNotificationPerson] = pydantic.Field(default=None)
    """
    Sender of the message notification.
    """

    word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="wordCount"),
        pydantic.Field(alias="wordCount", description="Count of words in the message body in the notification."),
    ] = None
    """
    Count of words in the message body in the notification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
