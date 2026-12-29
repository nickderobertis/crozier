

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .presentation_definition import PresentationDefinition


class CredentialObject(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the credential object
    """

    type: str = pydantic.Field()
    """
    Type identifier
    """

    credential_type: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="credentialType"),
        pydantic.Field(alias="credentialType", description="Types of credential being offered"),
    ]
    """
    Types of credential being offered
    """

    offer_reason: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="offerReason"),
        pydantic.Field(alias="offerReason", description="Reason for offering this credential"),
    ]
    """
    Reason for offering this credential
    """

    binding_methods: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="bindingMethods"),
        pydantic.Field(alias="bindingMethods", description="Supported binding methods"),
    ]
    """
    Supported binding methods
    """

    profile: str = pydantic.Field()
    """
    Supported cryptographic methods
    """

    issuance_policy: typing_extensions.Annotated[
        typing.Optional[PresentationDefinition],
        FieldMetadata(alias="issuancePolicy"),
        pydantic.Field(alias="issuancePolicy", description="Issuance policy definition"),
    ] = None
    """
    Issuance policy definition
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CredentialObject)
