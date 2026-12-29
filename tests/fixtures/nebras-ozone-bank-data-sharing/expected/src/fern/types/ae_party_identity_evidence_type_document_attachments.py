

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_evidence_attachment import AePartyIdentityEvidenceAttachment


class AePartyIdentityEvidenceTypeDocumentAttachments(UniversalBaseModel):
    """
    Attachments that provide evidence of the physical documents used to verify the identity of the customer
    """

    ae_party_identity_evidence_attachments: typing_extensions.Annotated[
        typing.List[AePartyIdentityEvidenceAttachment],
        FieldMetadata(alias="AEPartyIdentityEvidenceAttachments"),
        pydantic.Field(alias="AEPartyIdentityEvidenceAttachments", description="Attachment"),
    ]
    """
    Attachment
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
