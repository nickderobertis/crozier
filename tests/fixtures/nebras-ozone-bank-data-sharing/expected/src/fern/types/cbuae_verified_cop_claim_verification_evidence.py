

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_check_detail import AePartyIdentityCheckDetail
from .ae_party_identity_evidence_type_document_attachments import AePartyIdentityEvidenceTypeDocumentAttachments
from .ae_party_identity_evidence_type_electronic_record_attachments import (
    AePartyIdentityEvidenceTypeElectronicRecordAttachments,
)
from .document_evidence_details import DocumentEvidenceDetails
from .document_evidence_verifier import DocumentEvidenceVerifier
from .electronic_record_properties import ElectronicRecordProperties
from .iso_date_time import IsoDateTime


class CbuaeVerifiedCopClaimVerificationEvidence_Document(UniversalBaseModel):
    """
    The type of evidence allowed for providing verification.
    """

    type: typing.Literal["document"] = "document"
    check_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AePartyIdentityCheckDetail]],
        FieldMetadata(alias="checkDetails"),
        pydantic.Field(alias="checkDetails"),
    ] = None
    verifier: typing.Optional[DocumentEvidenceVerifier] = None
    time: typing.Optional[IsoDateTime] = None
    document_details: typing_extensions.Annotated[
        typing.Optional[DocumentEvidenceDetails],
        FieldMetadata(alias="documentDetails"),
        pydantic.Field(alias="documentDetails"),
    ] = None
    attachments: typing.Optional[AePartyIdentityEvidenceTypeDocumentAttachments] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CbuaeVerifiedCopClaimVerificationEvidence_ElectronicRecord(UniversalBaseModel):
    """
    The type of evidence allowed for providing verification.
    """

    type: typing.Literal["electronic_record"] = "electronic_record"
    check_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AePartyIdentityCheckDetail]],
        FieldMetadata(alias="checkDetails"),
        pydantic.Field(alias="checkDetails"),
    ] = None
    time: typing.Optional[IsoDateTime] = None
    record: typing.Optional[ElectronicRecordProperties] = None
    attachments: typing.Optional[AePartyIdentityEvidenceTypeElectronicRecordAttachments] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CbuaeVerifiedCopClaimVerificationEvidence = typing_extensions.Annotated[
    typing.Union[
        CbuaeVerifiedCopClaimVerificationEvidence_Document, CbuaeVerifiedCopClaimVerificationEvidence_ElectronicRecord
    ],
    pydantic.Field(discriminator="type"),
]
