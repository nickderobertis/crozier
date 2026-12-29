

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_common_debug_info import EnterpriseTopazSidekickCommonDebugInfo
from .enterprise_topaz_sidekick_common_document_access_type import EnterpriseTopazSidekickCommonDocumentAccessType
from .enterprise_topaz_sidekick_common_document_drive_document_metadata import (
    EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata,
)
from .enterprise_topaz_sidekick_common_document_justification import EnterpriseTopazSidekickCommonDocumentJustification
from .enterprise_topaz_sidekick_common_document_provenance import EnterpriseTopazSidekickCommonDocumentProvenance
from .enterprise_topaz_sidekick_common_document_reason import EnterpriseTopazSidekickCommonDocumentReason
from .enterprise_topaz_sidekick_common_document_type import EnterpriseTopazSidekickCommonDocumentType


class EnterpriseTopazSidekickCommonDocument(UniversalBaseModel):
    """
    Representation of a document. NEXT_TAG: 15
    """

    access_type: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickCommonDocumentAccessType],
        FieldMetadata(alias="accessType"),
        pydantic.Field(
            alias="accessType", description="Access type, i.e., whether the user has access to the document or not."
        ),
    ] = None
    """
    Access type, i.e., whether the user has access to the document or not.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickCommonDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Information for debugging."),
    ] = None
    """
    Information for debugging.
    """

    document_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentId"),
        pydantic.Field(alias="documentId", description="Document id."),
    ] = None
    """
    Document id.
    """

    drive_document_metadata: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadata],
        FieldMetadata(alias="driveDocumentMetadata"),
        pydantic.Field(alias="driveDocumentMetadata", description="Drive document metadata."),
    ] = None
    """
    Drive document metadata.
    """

    generic_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="genericUrl"),
        pydantic.Field(
            alias="genericUrl",
            description="Generic Drive-based url in the format of drive.google.com/open to be used for deeplink",
        ),
    ] = None
    """
    Generic Drive-based url in the format of drive.google.com/open to be used for deeplink
    """

    justification: typing.Optional[EnterpriseTopazSidekickCommonDocumentJustification] = pydantic.Field(default=None)
    """
    Justification on why the document is selected.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType", description="MIME type")
    ] = None
    """
    MIME type
    """

    provenance: typing.Optional[EnterpriseTopazSidekickCommonDocumentProvenance] = pydantic.Field(default=None)
    """
    Document provenance.
    """

    reason: typing.Optional[EnterpriseTopazSidekickCommonDocumentReason] = pydantic.Field(default=None)
    """
    Justification of why this document is being returned.
    """

    snippet: typing.Optional[str] = pydantic.Field(default=None)
    """
    A sampling of the text from the document.
    """

    thumbnail_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailUrl"),
        pydantic.Field(alias="thumbnailUrl", description="Thumbnail URL."),
    ] = None
    """
    Thumbnail URL.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the document.
    """

    type: typing.Optional[EnterpriseTopazSidekickCommonDocumentType] = pydantic.Field(default=None)
    """
    Type of the document.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Absolute URL of the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickCommonDocument)
