

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .service import Service
from .verification_method import VerificationMethod


class DidDocument(UniversalBaseModel):
    """
    A W3C compliant Prism DID document representation.
    """

    context: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="@context"),
        pydantic.Field(alias="@context", description="The JSON-LD context for the DID resolution result."),
    ] = None
    """
    The JSON-LD context for the DID resolution result.
    """

    id: str = pydantic.Field()
    """
    [DID subject](https://www.w3.org/TR/did-core/#did-subject).
    The value must match the DID that was given to the resolver.
    """

    controller: typing.Optional[str] = pydantic.Field(default=None)
    """
    [DID controller](https://www.w3.org/TR/did-core/#did-controller)
    """

    verification_method: typing_extensions.Annotated[
        typing.Optional[typing.List[VerificationMethod]],
        FieldMetadata(alias="verificationMethod"),
        pydantic.Field(alias="verificationMethod"),
    ] = None
    authentication: typing.Optional[typing.List[str]] = None
    assertion_method: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="assertionMethod"),
        pydantic.Field(alias="assertionMethod"),
    ] = None
    key_agreement: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="keyAgreement"), pydantic.Field(alias="keyAgreement")
    ] = None
    capability_invocation: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="capabilityInvocation"),
        pydantic.Field(alias="capabilityInvocation"),
    ] = None
    capability_delegation: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="capabilityDelegation"),
        pydantic.Field(alias="capabilityDelegation"),
    ] = None
    service: typing.Optional[typing.List[Service]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
