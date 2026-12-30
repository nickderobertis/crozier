

import typing

from .vehicle_fuel_choice_diesel_case import VehicleFuelChoiceDieselCase
from .vehicle_fuel_choice_gasoline_case import VehicleFuelChoiceGasolineCase
from .vehicle_fuel_choice_other import VehicleFuelChoiceOther

VehiclePowerChoiceIceCase = typing.Union[
    VehicleFuelChoiceDieselCase, VehicleFuelChoiceGasolineCase, VehicleFuelChoiceOther
]
