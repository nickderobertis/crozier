

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .did_document_dto_assertion_method_item import DidDocumentDtoAssertionMethodItem
from .did_document_dto_authentication_item import DidDocumentDtoAuthenticationItem
from .did_document_dto_capability_delegation_item import DidDocumentDtoCapabilityDelegationItem
from .did_document_dto_capability_invocation_item import DidDocumentDtoCapabilityInvocationItem
from .did_document_dto_context import DidDocumentDtoContext
from .did_document_dto_controller import DidDocumentDtoController
from .did_document_dto_key_agreement_item import DidDocumentDtoKeyAgreementItem
from .service_dto import ServiceDto
from .verification_method_dto import VerificationMethodDto


class DidDocumentDto(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[DidDocumentDtoContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    id: str
    also_known_as: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="alsoKnownAs"), pydantic.Field(alias="alsoKnownAs")
    ] = None
    controller: typing.Optional[DidDocumentDtoController] = None
    verification_method: typing_extensions.Annotated[
        typing.Optional[typing.List[VerificationMethodDto]],
        FieldMetadata(alias="verificationMethod"),
        pydantic.Field(alias="verificationMethod"),
    ] = None
    service: typing.Optional[typing.List[ServiceDto]] = None
    public_key: typing_extensions.Annotated[
        typing.Optional[typing.List[VerificationMethodDto]],
        FieldMetadata(alias="publicKey"),
        pydantic.Field(alias="publicKey"),
    ] = None
    authentication: typing.Optional[typing.List[DidDocumentDtoAuthenticationItem]] = None
    assertion_method: typing_extensions.Annotated[
        typing.Optional[typing.List[DidDocumentDtoAssertionMethodItem]],
        FieldMetadata(alias="assertionMethod"),
        pydantic.Field(alias="assertionMethod"),
    ] = None
    key_agreement: typing_extensions.Annotated[
        typing.Optional[typing.List[DidDocumentDtoKeyAgreementItem]],
        FieldMetadata(alias="keyAgreement"),
        pydantic.Field(alias="keyAgreement"),
    ] = None
    capability_invocation: typing_extensions.Annotated[
        typing.Optional[typing.List[DidDocumentDtoCapabilityInvocationItem]],
        FieldMetadata(alias="capabilityInvocation"),
        pydantic.Field(alias="capabilityInvocation"),
    ] = None
    capability_delegation: typing_extensions.Annotated[
        typing.Optional[typing.List[DidDocumentDtoCapabilityDelegationItem]],
        FieldMetadata(alias="capabilityDelegation"),
        pydantic.Field(alias="capabilityDelegation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
