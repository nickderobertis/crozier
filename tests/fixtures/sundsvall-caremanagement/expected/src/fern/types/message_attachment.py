

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .message_attachment_sender_role import MessageAttachmentSenderRole


class MessageAttachment(UniversalBaseModel):
    """
    Metadata of a file attached to a message. Download the content via GET .../messages/{messageId}/attachments/{id}/file
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    file_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fileName"), pydantic.Field(alias="fileName", description="File name")
    ] = None
    """
    File name
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType", description="Mime type")
    ] = None
    """
    Mime type
    """

    file_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fileSize"),
        pydantic.Field(alias="fileSize", description="File size in bytes"),
    ] = None
    """
    File size in bytes
    """

    sender_role: typing_extensions.Annotated[
        typing.Optional[MessageAttachmentSenderRole],
        FieldMetadata(alias="senderRole"),
        pydantic.Field(
            alias="senderRole",
            description="Who sent the file, derived from the message direction: CLIENT (applicant, INBOUND) or CASEWORKER (caseworker, OUTBOUND)",
        ),
    ] = None
    """
    Who sent the file, derived from the message direction: CLIENT (applicant, INBOUND) or CASEWORKER (caseworker, OUTBOUND)
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
