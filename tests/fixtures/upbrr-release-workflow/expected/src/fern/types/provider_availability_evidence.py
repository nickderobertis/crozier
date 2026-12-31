

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .identity_provider import IdentityProvider
from .provider_availability_status import ProviderAvailabilityStatus


class ProviderAvailabilityEvidence(UniversalBaseModel):
    provider: typing_extensions.Annotated[
        IdentityProvider, FieldMetadata(alias="Provider"), pydantic.Field(alias="Provider")
    ]
    source: typing_extensions.Annotated[str, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]
    status: typing_extensions.Annotated[
        ProviderAvailabilityStatus, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
