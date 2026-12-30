

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .launch_data import LaunchData


class ProviderCatalogProvidersItem(UniversalBaseModel):
    provider_id: typing_extensions.Annotated[int, FieldMetadata(alias="providerId"), pydantic.Field(alias="providerId")]
    key: str
    name: str
    logo: typing.Optional[str] = None
    display_priority: typing_extensions.Annotated[
        int, FieldMetadata(alias="displayPriority"), pydantic.Field(alias="displayPriority")
    ]
    launch: LaunchData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
