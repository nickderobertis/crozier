

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_key_jwk import PublicKeyJwk


class VerificationMethod(UniversalBaseModel):
    """
    A cryptographic public key expressed in the DID document. https://www.w3.org/TR/did-core/#verification-methods
    """

    id: str = pydantic.Field()
    """
    The identifier for the verification method.
    """

    type: str = pydantic.Field()
    """
    The type of the verification method.
    """

    controller: str = pydantic.Field()
    """
    The DID that controls the verification method.
    """

    public_key_jwk: typing_extensions.Annotated[
        PublicKeyJwk, FieldMetadata(alias="publicKeyJwk"), pydantic.Field(alias="publicKeyJwk")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
