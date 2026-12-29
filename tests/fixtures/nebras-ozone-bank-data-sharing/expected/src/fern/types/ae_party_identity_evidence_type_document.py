

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_check_detail import AePartyIdentityCheckDetail
from .ae_party_identity_evidence_type_document_attachments import AePartyIdentityEvidenceTypeDocumentAttachments
from .document_evidence_details import DocumentEvidenceDetails
from .document_evidence_verifier import DocumentEvidenceVerifier
from .iso_date_time import IsoDateTime


class AePartyIdentityEvidenceTypeDocument(UniversalBaseModel):
    """
    Document Evidence
    [https://openid.net/specs/openid-connect-4-identity-assurance-1_0.html#name-evidence-type-document](https://openid.net/specs/openid-connect-4-identity-assurance-1_0.html#name-evidence-type-document)
    """

    check_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AePartyIdentityCheckDetail]],
        FieldMetadata(alias="checkDetails"),
        pydantic.Field(
            alias="checkDetails",
            description="Details of one-or-more methods used to verify a physical document that asserts the identity of the customer",
        ),
    ] = None
    """
    Details of one-or-more methods used to verify a physical document that asserts the identity of the customer
    """

    verifier: typing.Optional[DocumentEvidenceVerifier] = None
    time: typing.Optional[IsoDateTime] = None
    document_details: typing_extensions.Annotated[
        typing.Optional[DocumentEvidenceDetails],
        FieldMetadata(alias="documentDetails"),
        pydantic.Field(alias="documentDetails"),
    ] = None
    attachments: typing.Optional[AePartyIdentityEvidenceTypeDocumentAttachments] = pydantic.Field(default=None)
    """
    Attachments that provide evidence of the physical documents used to verify the identity of the customer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
