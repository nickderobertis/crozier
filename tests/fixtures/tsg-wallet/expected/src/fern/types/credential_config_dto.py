

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credential_config_dto_proof_type import CredentialConfigDtoProofType
from .credential_subject import CredentialSubject


class CredentialConfigDto(UniversalBaseModel):
    context: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of JSON-LD contexts applied to the credential
    """

    type: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Types that classify the credential
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the credential configuration
    """

    proof_type: typing_extensions.Annotated[
        CredentialConfigDtoProofType,
        FieldMetadata(alias="proofType"),
        pydantic.Field(alias="proofType", description="Type of proof used for the credential"),
    ]
    """
    Type of proof used for the credential
    """

    key_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyId"),
        pydantic.Field(alias="keyId", description="Optional key identifier associated with the credential"),
    ] = None
    """
    Optional key identifier associated with the credential
    """

    credential_subject: typing_extensions.Annotated[
        CredentialSubject,
        FieldMetadata(alias="credentialSubject"),
        pydantic.Field(alias="credentialSubject", description="The credential subject details"),
    ]
    """
    The credential subject details
    """

    revocable: bool = pydantic.Field()
    """
    Indicates whether the credential is revocable
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
