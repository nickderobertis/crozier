

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vehicle_battery import VehicleBattery
from .vehicle_electric_motor_list import VehicleElectricMotorList


class VehiclePowerChoiceElectricCase(UniversalBaseModel):
    """
    Electric powered vehicle
    """

    battery: typing.Optional[VehicleBattery] = None
    electric_motor: typing_extensions.Annotated[
        typing.Optional[VehicleElectricMotorList],
        FieldMetadata(alias="electric-motor"),
        pydantic.Field(alias="electric-motor"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
