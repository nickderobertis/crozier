

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChatMessageAttachment(UniversalBaseModel):
    teams_app_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="teamsAppId"),
        pydantic.Field(
            alias="teamsAppId",
            description="The ID of the Teams app that is associated with the attachment. The property is used to attribute a Teams message card to the specified app",
        ),
    ] = None
    """
    The ID of the Teams app that is associated with the attachment. The property is used to attribute a Teams message card to the specified app
    """

    content_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentUrl"),
        pydantic.Field(alias="contentUrl", description="The URL for the content of the attachment"),
    ] = None
    """
    The URL for the content of the attachment
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the attachment
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Read-only. The unique ID of the attachment
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description="The media type of the content attachment. The possible values are: reference: The attachment is a link to another file. Populate the contentURL with the link to the object.forwardedMessageReference: The attachment is a reference to a forwarded message. Populate the content with the original message context.Any contentType that is supported by the Bot Framework's Attachment object.application/vnd.microsoft.card.codesnippet: A code snippet. application/vnd.microsoft.card.announcement: An announcement header",
        ),
    ] = None
    """
    The media type of the content attachment. The possible values are: reference: The attachment is a link to another file. Populate the contentURL with the link to the object.forwardedMessageReference: The attachment is a reference to a forwarded message. Populate the content with the original message context.Any contentType that is supported by the Bot Framework's Attachment object.application/vnd.microsoft.card.codesnippet: A code snippet. application/vnd.microsoft.card.announcement: An announcement header
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content of the attachment. If the attachment is a rich card, set the property to the rich card object. This property and contentUrl are mutually exclusive
    """

    thumbnail_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailUrl"),
        pydantic.Field(
            alias="thumbnailUrl",
            description="The URL to a thumbnail image that the channel can use if it supports using an alternative, smaller form of content or contentUrl. For example, if you set contentType to application/word and set contentUrl to the location of the Word document, you might include a thumbnail image that represents the document. The channel could display the thumbnail image instead of the document. When the user selects the image, the channel would open the document",
        ),
    ] = None
    """
    The URL to a thumbnail image that the channel can use if it supports using an alternative, smaller form of content or contentUrl. For example, if you set contentType to application/word and set contentUrl to the location of the Word document, you might include a thumbnail image that represents the document. The channel could display the thumbnail image instead of the document. When the user selects the image, the channel would open the document
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
