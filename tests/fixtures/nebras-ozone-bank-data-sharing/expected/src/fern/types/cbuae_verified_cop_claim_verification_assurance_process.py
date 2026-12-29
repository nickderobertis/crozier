

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_verified_cop_claim_verification_assurance_process_assurance_details_item import (
    CbuaeVerifiedCopClaimVerificationAssuranceProcessAssuranceDetailsItem,
)


class CbuaeVerifiedCopClaimVerificationAssuranceProcess(UniversalBaseModel):
    """
    Determines the assurance process that was followed. This reflects how the evidence meets the requirements of the TrustFramework and AssuranceLevel.
    """

    policy: str = pydantic.Field()
    """
    Representing the standard or policy that was followed.
    """

    procedure: str = pydantic.Field()
    """
    Representing a specific procedure from the policy that was followed.
    """

    assurance_details: typing_extensions.Annotated[
        typing.List[CbuaeVerifiedCopClaimVerificationAssuranceProcessAssuranceDetailsItem],
        FieldMetadata(alias="assuranceDetails"),
        pydantic.Field(
            alias="assuranceDetails", description="Denoting the details about how the evidence complies with the policy"
        ),
    ]
    """
    Denoting the details about how the evidence complies with the policy
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
