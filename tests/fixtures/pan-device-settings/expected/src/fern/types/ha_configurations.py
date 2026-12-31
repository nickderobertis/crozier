

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group import HaConfigurationsGroup
from .ha_configurations_interface import HaConfigurationsInterface


class HaConfigurations(UniversalBaseModel):
    device: typing.Optional[str] = pydantic.Field(default=None)
    """
    Device ID (numeric only)
    """

    enabled: typing.Optional[bool] = None
    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Location identifier
    """

    interface: HaConfigurationsInterface
    group: HaConfigurationsGroup

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
