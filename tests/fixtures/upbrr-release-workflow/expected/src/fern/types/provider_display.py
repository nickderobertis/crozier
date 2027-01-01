

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .identity_provenance import IdentityProvenance
from .identity_provider import IdentityProvider
from .provider_display_details import ProviderDisplayDetails
from .provider_display_summary import ProviderDisplaySummary


class ProviderDisplay(UniversalBaseModel):
    details: typing_extensions.Annotated[
        ProviderDisplayDetails, FieldMetadata(alias="Details"), pydantic.Field(alias="Details")
    ]
    display_id: typing_extensions.Annotated[str, FieldMetadata(alias="DisplayID"), pydantic.Field(alias="DisplayID")]
    id: typing_extensions.Annotated[int, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    provenance: typing_extensions.Annotated[
        IdentityProvenance, FieldMetadata(alias="Provenance"), pydantic.Field(alias="Provenance")
    ]
    provider: typing_extensions.Annotated[
        IdentityProvider, FieldMetadata(alias="Provider"), pydantic.Field(alias="Provider")
    ]
    summary: typing_extensions.Annotated[
        ProviderDisplaySummary, FieldMetadata(alias="Summary"), pydantic.Field(alias="Summary")
    ]
    summary_available: typing_extensions.Annotated[
        bool, FieldMetadata(alias="SummaryAvailable"), pydantic.Field(alias="SummaryAvailable")
    ]
    url: typing_extensions.Annotated[str, FieldMetadata(alias="URL"), pydantic.Field(alias="URL")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
