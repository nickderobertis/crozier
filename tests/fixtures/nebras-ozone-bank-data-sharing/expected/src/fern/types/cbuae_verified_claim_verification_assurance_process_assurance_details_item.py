

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_verified_claim_verification_assurance_process_assurance_details_item_evidence_ref_item import (
    CbuaeVerifiedClaimVerificationAssuranceProcessAssuranceDetailsItemEvidenceRefItem,
)


class CbuaeVerifiedClaimVerificationAssuranceProcessAssuranceDetailsItem(UniversalBaseModel):
    """
    The properties of each assurance process implemented by the LFI to verify the details of a given customer
    """

    assurance_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="assuranceType"),
        pydantic.Field(
            alias="assuranceType",
            description="String denoting which part of the assurance_process the evidence fulfils",
        ),
    ]
    """
    String denoting which part of the assurance_process the evidence fulfils
    """

    assurance_classification: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="assuranceClassification"),
        pydantic.Field(
            alias="assuranceClassification",
            description="String reflecting how the evidence has been classified or measured as required by the TrustFramework",
        ),
    ]
    """
    String reflecting how the evidence has been classified or measured as required by the TrustFramework
    """

    evidence_ref: typing_extensions.Annotated[
        typing.List[CbuaeVerifiedClaimVerificationAssuranceProcessAssuranceDetailsItemEvidenceRefItem],
        FieldMetadata(alias="evidenceRef"),
        pydantic.Field(alias="evidenceRef", description="Evidence being referred to"),
    ]
    """
    Evidence being referred to
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
