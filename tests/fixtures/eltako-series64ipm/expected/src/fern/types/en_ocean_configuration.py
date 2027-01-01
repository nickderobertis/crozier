

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .en_ocean_configuration_repeater_level import EnOceanConfigurationRepeaterLevel
from .en_ocean_configuration_repeater_mode import EnOceanConfigurationRepeaterMode


class EnOceanConfiguration(UniversalBaseModel):
    """
    Unites EnOcean specific settings and information.
    """

    base_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="baseId"), pydantic.Field(alias="baseId")
    ] = None
    repeater_level: typing_extensions.Annotated[
        typing.Optional[EnOceanConfigurationRepeaterLevel],
        FieldMetadata(alias="repeaterLevel"),
        pydantic.Field(alias="repeaterLevel"),
    ] = None
    repeater_mode: typing_extensions.Annotated[
        typing.Optional[EnOceanConfigurationRepeaterMode],
        FieldMetadata(alias="repeaterMode"),
        pydantic.Field(alias="repeaterMode"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
