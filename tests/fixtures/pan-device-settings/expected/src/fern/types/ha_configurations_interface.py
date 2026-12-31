

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ha_configurations_interface_ha1 import HaConfigurationsInterfaceHa1
from .ha_configurations_interface_ha1backup import HaConfigurationsInterfaceHa1Backup
from .ha_configurations_interface_ha2 import HaConfigurationsInterfaceHa2
from .ha_configurations_interface_ha2backup import HaConfigurationsInterfaceHa2Backup
from .ha_configurations_interface_ha3 import HaConfigurationsInterfaceHa3


class HaConfigurationsInterface(UniversalBaseModel):
    ha1: HaConfigurationsInterfaceHa1
    ha1backup: typing_extensions.Annotated[
        typing.Optional[HaConfigurationsInterfaceHa1Backup],
        FieldMetadata(alias="ha1_backup"),
        pydantic.Field(alias="ha1_backup"),
    ] = None
    ha2: HaConfigurationsInterfaceHa2
    ha2backup: typing_extensions.Annotated[
        typing.Optional[HaConfigurationsInterfaceHa2Backup],
        FieldMetadata(alias="ha2_backup"),
        pydantic.Field(alias="ha2_backup"),
    ] = None
    ha3: typing.Optional[HaConfigurationsInterfaceHa3] = pydantic.Field(default=None)
    """
    HA3 interface for session synchronization (Active/Active mode)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
