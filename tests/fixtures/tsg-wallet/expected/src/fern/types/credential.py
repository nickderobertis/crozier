

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credential_context_item import CredentialContextItem
from .credential_credential_status import CredentialCredentialStatus
from .credential_credential_subject import CredentialCredentialSubject


class Credential(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.List[CredentialContextItem], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    type: typing.List[str]
    id: typing.Optional[str] = None
    credential_subject: typing_extensions.Annotated[
        CredentialCredentialSubject, FieldMetadata(alias="credentialSubject"), pydantic.Field(alias="credentialSubject")
    ]
    issuer: str
    issuance_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="issuanceDate"), pydantic.Field(alias="issuanceDate")
    ] = None
    expiration_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="expirationDate"), pydantic.Field(alias="expirationDate")
    ] = None
    valid_from: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="validFrom"), pydantic.Field(alias="validFrom")
    ] = None
    valid_until: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="validUntil"), pydantic.Field(alias="validUntil")
    ] = None
    evidence: typing.Optional[typing.Dict[str, typing.Any]] = None
    credential_status: typing_extensions.Annotated[
        typing.Optional[CredentialCredentialStatus],
        FieldMetadata(alias="credentialStatus"),
        pydantic.Field(alias="credentialStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
