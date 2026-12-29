

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_verified_claim_claims import CbuaeVerifiedClaimClaims
from .cbuae_verified_claim_verification import CbuaeVerifiedClaimVerification


class CbuaeVerifiedClaim(UniversalBaseModel):
    """
    Verified Claims :This is Required field for Cbuae
    Container object containing entries for the trust framework and the evidence used to verify the customer claims
    """

    verification: typing.Optional[CbuaeVerifiedClaimVerification] = pydantic.Field(default=None)
    """
    Verification
    """

    claims: CbuaeVerifiedClaimClaims = pydantic.Field()
    """
    Claims related to a person or a business.
    * When `customerCategory` is provided in the response and the value is set to `Retail` then `identityType` 
      must be set to  `Person`.
    
    * When `customerCategory` is provided in the response and the value is set to `SME` or `Corporate` then 
      `identityType` must be set to `Business`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
