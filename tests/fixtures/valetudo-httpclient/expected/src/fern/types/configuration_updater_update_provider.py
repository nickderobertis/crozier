

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_updater_update_provider_type import ConfigurationUpdaterUpdateProviderType


class ConfigurationUpdaterUpdateProvider(UniversalBaseModel):
    type: ConfigurationUpdaterUpdateProviderType
    implementation_specific_config: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="implementationSpecificConfig"),
        pydantic.Field(alias="implementationSpecificConfig"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
