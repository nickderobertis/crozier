

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_verified_cop_claim_verification_assurance_process_assurance_details_item_evidence_ref_item_evidence_metadata import (
    CbuaeVerifiedCopClaimVerificationAssuranceProcessAssuranceDetailsItemEvidenceRefItemEvidenceMetadata,
)


class CbuaeVerifiedCopClaimVerificationAssuranceProcessAssuranceDetailsItemEvidenceRefItem(UniversalBaseModel):
    """
    The properties of each assurance process implemented by the LFI to verify the details of a given customer
    """

    txn: str = pydantic.Field()
    """
    Identifier referring to the txn used in the CheckDetails.
    """

    evidence_metadata: typing_extensions.Annotated[
        CbuaeVerifiedCopClaimVerificationAssuranceProcessAssuranceDetailsItemEvidenceRefItemEvidenceMetadata,
        FieldMetadata(alias="evidenceMetadata"),
        pydantic.Field(
            alias="evidenceMetadata",
            description="Object indicating any meta data about the evidence that is required by the AssuranceProcess in order to demonstrate compliance with the TrustFramework. It has the following sub-elements",
        ),
    ]
    """
    Object indicating any meta data about the evidence that is required by the AssuranceProcess in order to demonstrate compliance with the TrustFramework. It has the following sub-elements
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
