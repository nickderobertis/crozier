

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_verified_claim_verification_assurance_process import CbuaeVerifiedClaimVerificationAssuranceProcess
from .cbuae_verified_claim_verification_evidence import CbuaeVerifiedClaimVerificationEvidence
from .cbuae_verified_claim_verification_trust_framework import CbuaeVerifiedClaimVerificationTrustFramework


class CbuaeVerifiedClaimVerification(UniversalBaseModel):
    """
    Verification
    """

    trust_framework: typing_extensions.Annotated[
        CbuaeVerifiedClaimVerificationTrustFramework,
        FieldMetadata(alias="trustFramework"),
        pydantic.Field(
            alias="trustFramework",
            description='Identifies the trust framework used for customer verification. For UAE the value "FI" is used, to indicate the FI has carried out verification of the customer details based on their processes that adhere to legislation for KYC and AML.',
        ),
    ]
    """
    Identifies the trust framework used for customer verification. For UAE the value "FI" is used, to indicate the FI has carried out verification of the customer details based on their processes that adhere to legislation for KYC and AML.
    """

    assurance_level: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assuranceLevel"),
        pydantic.Field(
            alias="assuranceLevel",
            description="Determines the assurance level associated with the customer in the respective VerifiedClaims.",
        ),
    ] = None
    """
    Determines the assurance level associated with the customer in the respective VerifiedClaims.
    """

    assurance_process: typing_extensions.Annotated[
        typing.Optional[CbuaeVerifiedClaimVerificationAssuranceProcess],
        FieldMetadata(alias="assuranceProcess"),
        pydantic.Field(
            alias="assuranceProcess",
            description="Determines the assurance process that was followed. This reflects how the evidence meets the requirements of the TrustFramework and AssuranceLevel.",
        ),
    ] = None
    """
    Determines the assurance process that was followed. This reflects how the evidence meets the requirements of the TrustFramework and AssuranceLevel.
    """

    time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Representing the date and time when the identity verification process took place. All dates in the JSON payloads are represented in ISO 8601 date-time format. All date-time fields in responses must include the timezone. An example is below: 2017-04-05T10:43:07+00:00
    """

    verification_process: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="verificationProcess"),
        pydantic.Field(
            alias="verificationProcess",
            description="Unique reference to the identity verification process as performed by the OP.",
        ),
    ] = None
    """
    Unique reference to the identity verification process as performed by the OP.
    """

    evidence: typing.Optional[CbuaeVerifiedClaimVerificationEvidence] = pydantic.Field(default=None)
    """
    The type of evidence allowed for providing verification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
