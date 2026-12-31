

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attachment_document_type import AttachmentDocumentType
from .attachment_sender_role import AttachmentSenderRole


class Attachment(UniversalBaseModel):
    """
    Attachment model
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

    document_type: typing_extensions.Annotated[
        typing.Optional[AttachmentDocumentType],
        FieldMetadata(alias="documentType"),
        pydantic.Field(
            alias="documentType",
            description="What kind of document this is: APPLICATION (citizen's application files), CONVERSATION (sent in a message thread), GENERATED (a consolidated PDF produced by the platform), ERRAND (uploaded directly to the errand), CASE_DATA (a case-data document for the errand), DECISION (a decision document for the errand) or MESSAGE_HISTORY (the archived conversation PDF for a closed errand)",
        ),
    ] = None
    """
    What kind of document this is: APPLICATION (citizen's application files), CONVERSATION (sent in a message thread), GENERATED (a consolidated PDF produced by the platform), ERRAND (uploaded directly to the errand), CASE_DATA (a case-data document for the errand), DECISION (a decision document for the errand) or MESSAGE_HISTORY (the archived conversation PDF for a closed errand)
    """

    sender_role: typing_extensions.Annotated[
        typing.Optional[AttachmentSenderRole],
        FieldMetadata(alias="senderRole"),
        pydantic.Field(
            alias="senderRole",
            description="Who the file came from: CLIENT (applicant) or CASEWORKER (caseworker). May be null for files predating the distinction or with no clear sender.",
        ),
    ] = None
    """
    Who the file came from: CLIENT (applicant) or CASEWORKER (caseworker). May be null for files predating the distinction or with no clear sender.
    """

    message_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="messageId"),
        pydantic.Field(
            alias="messageId",
            description="For CONVERSATION attachments, the id of the message the file is attached to — download it via .../messages/{messageId}/attachments/{id}/file. Null for non-conversation attachments, which download via .../attachments/{id}/file.",
        ),
    ] = None
    """
    For CONVERSATION attachments, the id of the message the file is attached to — download it via .../messages/{messageId}/attachments/{id}/file. Null for non-conversation attachments, which download via .../attachments/{id}/file.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Modified timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
