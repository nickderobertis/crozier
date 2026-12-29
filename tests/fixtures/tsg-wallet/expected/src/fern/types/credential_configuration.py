

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credential_configuration_format import CredentialConfigurationFormat
from .credential_configuration_proof_types_supported_value import CredentialConfigurationProofTypesSupportedValue
from .credential_definition import CredentialDefinition
from .credential_metadata import CredentialMetadata


class CredentialConfiguration(UniversalBaseModel):
    format: CredentialConfigurationFormat
    context: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    scope: typing.Optional[str] = None
    cryptographic_binding_methods_supported: typing.Optional[typing.List[str]] = None
    credential_signing_alg_values_supported: typing.Optional[typing.List[str]] = None
    proof_types_supported: typing.Optional[typing.Dict[str, CredentialConfigurationProofTypesSupportedValue]] = None
    credential_definition: CredentialDefinition
    credential_metadata: typing.Optional[CredentialMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
