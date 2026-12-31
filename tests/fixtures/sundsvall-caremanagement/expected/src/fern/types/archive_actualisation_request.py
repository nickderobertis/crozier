

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ArchiveActualisationRequest(UniversalBaseModel):
    """
    Optional metadata for archiving a document to a Lifecare actualisation.
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(
            alias="errandId",
            description="The id of the caremanagement errand the archive concerns. When present, the target actualisation id is recorded on the errand as a Decision(ACTUALISATION) — setting the errand's Lifecare actualisation to the one archived to.",
        ),
    ] = None
    """
    The id of the caremanagement errand the archive concerns. When present, the target actualisation id is recorded on the errand as a Decision(ACTUALISATION) — setting the errand's Lifecare actualisation to the one archived to.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The document title shown in Lifecare. Defaults to the uploaded file name when omitted.
    """

    document_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentType"),
        pydantic.Field(
            alias="documentType",
            description="The Lifecare InsertDocumentType code for the document. Server default when omitted.",
        ),
    ] = None
    """
    The Lifecare InsertDocumentType code for the document. Server default when omitted.
    """

    document_sender_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentSenderType"),
        pydantic.Field(
            alias="documentSenderType",
            description="The Lifecare InsertDocumentSenderType code for the document. Server default when omitted.",
        ),
    ] = None
    """
    The Lifecare InsertDocumentSenderType code for the document. Server default when omitted.
    """

    sender_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="senderName"),
        pydantic.Field(
            alias="senderName", description="The sender name shown in Lifecare. Server default when omitted."
        ),
    ] = None
    """
    The sender name shown in Lifecare. Server default when omitted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
