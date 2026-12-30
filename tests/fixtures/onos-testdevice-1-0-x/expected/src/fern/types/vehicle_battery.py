

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vehicle_battery_material import VehicleBatteryMaterial


class VehicleBattery(UniversalBaseModel):
    """
    Battery configuration
    """

    capacity: int = pydantic.Field()
    """
    the battery capacity
    """

    material: typing.Optional[VehicleBatteryMaterial] = pydantic.Field(default=None)
    """
    Battery material - here we choose to use an enumeration instead
    of a choice with cases as the choice is very simple with no qualifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
