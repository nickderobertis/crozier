

import typing

from .vehicle_power_choice_electric_case import VehiclePowerChoiceElectricCase
from .vehicle_power_choice_ice_case import VehiclePowerChoiceIceCase

Vehicle = typing.Union[VehiclePowerChoiceElectricCase, VehiclePowerChoiceIceCase]
