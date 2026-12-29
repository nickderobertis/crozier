

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_verified_cop_claim_organisation_claims import CbuaeVerifiedCopClaimOrganisationClaims
from .cbuae_verified_cop_claim_verification import CbuaeVerifiedCopClaimVerification
from .confirmation_of_payee_person_claims import ConfirmationOfPayeePersonClaims


class CbuaeVerifiedCopClaim(UniversalBaseModel):
    """
    Verified Claims :This is Required field for Cbuae
    Container object containing entries for the trust framework and the evidence used to verify the customer claims
    """

    verification: typing.Optional[CbuaeVerifiedCopClaimVerification] = pydantic.Field(default=None)
    """
    Verification
    """

    claims: typing.Optional[ConfirmationOfPayeePersonClaims] = None
    organisation_claims: typing_extensions.Annotated[
        typing.Optional[CbuaeVerifiedCopClaimOrganisationClaims],
        FieldMetadata(alias="organisationClaims"),
        pydantic.Field(alias="organisationClaims", description="Claims related to a business entity"),
    ] = None
    """
    Claims related to a business entity
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
