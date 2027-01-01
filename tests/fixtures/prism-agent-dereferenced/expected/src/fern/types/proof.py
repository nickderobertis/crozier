

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Proof(UniversalBaseModel):
    """
    A digital signature over the Credential Schema for the sake of asserting authorship. A piece of Metadata.
    """

    type: str = pydantic.Field()
    """
    The type of cryptographic signature algorithm used to generate the proof.
    """

    created: dt.datetime = pydantic.Field()
    """
    The date and time at which the proof was created, in UTC format. This field is used to ensure that the proof was generated before or at the same time as the credential schema itself.
    """

    verification_method: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="verificationMethod"),
        pydantic.Field(
            alias="verificationMethod",
            description="The verification method used to generate the proof. This is usually a DID and key ID combination that can be used to look up the public key needed to verify the proof.",
        ),
    ]
    """
    The verification method used to generate the proof. This is usually a DID and key ID combination that can be used to look up the public key needed to verify the proof.
    """

    proof_purpose: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="proofPurpose"),
        pydantic.Field(
            alias="proofPurpose",
            description="The purpose of the proof (for example: `assertionMethod`). This indicates that the proof is being used to assert that the issuer really issued this credential schema instance.",
        ),
    ]
    """
    The purpose of the proof (for example: `assertionMethod`). This indicates that the proof is being used to assert that the issuer really issued this credential schema instance.
    """

    proof_value: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="proofValue"),
        pydantic.Field(
            alias="proofValue",
            description="The cryptographic signature value that was generated using the private key associated with the verification method, and which can be used to verify the proof.",
        ),
    ]
    """
    The cryptographic signature value that was generated using the private key associated with the verification method, and which can be used to verify the proof.
    """

    jws: str = pydantic.Field()
    """
    The JSON Web Signature (JWS) that contains the proof information.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    It specifies the domain context within which the credential schema and proof are being used
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
