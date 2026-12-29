



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .additional_properties_unch_target import AdditionalPropertiesUnchTarget
    from .additional_property_target import AdditionalPropertyTarget
    from .additional_property_unchanged import AdditionalPropertyUnchanged
    from .cont1a import Cont1A
    from .cont1a_cont2a import Cont1ACont2A
    from .cont1a_cont2a_leaf2e import Cont1ACont2ALeaf2E
    from .cont1a_list2a import Cont1AList2A
    from .cont1a_list2a_list import Cont1AList2AList
    from .cont1a_list4 import Cont1AList4
    from .cont1a_list4list import Cont1AList4List
    from .cont1a_list4list4a import Cont1AList4List4A
    from .cont1a_list4list4a_list import Cont1AList4List4AList
    from .cont1a_list5 import Cont1AList5
    from .cont1a_list5list import Cont1AList5List
    from .cont1b_state import Cont1BState
    from .cont1b_state_list2b import Cont1BStateList2B
    from .cont1b_state_list2b_list import Cont1BStateList2BList
    from .leaf_at_top_level import LeafAtTopLevel
    from .leaf_ref_option import LeafRefOption
    from .leaf_ref_options import LeafRefOptions
    from .list1a import List1A
    from .list1a_list import List1AList
    from .switch import Switch
    from .switch_attribute import SwitchAttribute
    from .switch_attribute_list import SwitchAttributeList
    from .switch_list import SwitchList
    from .switch_model import SwitchModel
    from .switch_model_attribute import SwitchModelAttribute
    from .switch_model_attribute_list import SwitchModelAttributeList
    from .switch_model_list import SwitchModelList
    from .switch_model_port import SwitchModelPort
    from .switch_model_port_list import SwitchModelPortList
    from .switch_model_port_speeds import SwitchModelPortSpeeds
    from .switch_model_port_speeds_item import SwitchModelPortSpeedsItem
    from .switch_port import SwitchPort
    from .switch_port_list import SwitchPortList
    from .switch_state import SwitchState
    from .vehicle import Vehicle
    from .vehicle_battery import VehicleBattery
    from .vehicle_battery_material import VehicleBatteryMaterial
    from .vehicle_electric_motor import VehicleElectricMotor
    from .vehicle_electric_motor_list import VehicleElectricMotorList
    from .vehicle_fuel_choice_diesel_case import VehicleFuelChoiceDieselCase
    from .vehicle_fuel_choice_gasoline_case import VehicleFuelChoiceGasolineCase
    from .vehicle_fuel_choice_other import VehicleFuelChoiceOther
    from .vehicle_list import VehicleList
    from .vehicle_power_choice_electric_case import VehiclePowerChoiceElectricCase
    from .vehicle_power_choice_ice_case import VehiclePowerChoiceIceCase
    from .vehicle_power_choice_ice_case_engine_position import VehiclePowerChoiceIceCaseEnginePosition
    from .vehicle_under_carriage import VehicleUnderCarriage
    from .vehicle_under_carriage_traction_choice_tracks_case import VehicleUnderCarriageTractionChoiceTracksCase
    from .vehicle_under_carriage_traction_choice_tracks_case_track_type import (
        VehicleUnderCarriageTractionChoiceTracksCaseTrackType,
    )
    from .vehicle_under_carriage_traction_choice_wheels_case import VehicleUnderCarriageTractionChoiceWheelsCase
_dynamic_imports: typing.Dict[str, str] = {
    "AdditionalPropertiesUnchTarget": ".additional_properties_unch_target",
    "AdditionalPropertyTarget": ".additional_property_target",
    "AdditionalPropertyUnchanged": ".additional_property_unchanged",
    "Cont1A": ".cont1a",
    "Cont1ACont2A": ".cont1a_cont2a",
    "Cont1ACont2ALeaf2E": ".cont1a_cont2a_leaf2e",
    "Cont1AList2A": ".cont1a_list2a",
    "Cont1AList2AList": ".cont1a_list2a_list",
    "Cont1AList4": ".cont1a_list4",
    "Cont1AList4List": ".cont1a_list4list",
    "Cont1AList4List4A": ".cont1a_list4list4a",
    "Cont1AList4List4AList": ".cont1a_list4list4a_list",
    "Cont1AList5": ".cont1a_list5",
    "Cont1AList5List": ".cont1a_list5list",
    "Cont1BState": ".cont1b_state",
    "Cont1BStateList2B": ".cont1b_state_list2b",
    "Cont1BStateList2BList": ".cont1b_state_list2b_list",
    "LeafAtTopLevel": ".leaf_at_top_level",
    "LeafRefOption": ".leaf_ref_option",
    "LeafRefOptions": ".leaf_ref_options",
    "List1A": ".list1a",
    "List1AList": ".list1a_list",
    "Switch": ".switch",
    "SwitchAttribute": ".switch_attribute",
    "SwitchAttributeList": ".switch_attribute_list",
    "SwitchList": ".switch_list",
    "SwitchModel": ".switch_model",
    "SwitchModelAttribute": ".switch_model_attribute",
    "SwitchModelAttributeList": ".switch_model_attribute_list",
    "SwitchModelList": ".switch_model_list",
    "SwitchModelPort": ".switch_model_port",
    "SwitchModelPortList": ".switch_model_port_list",
    "SwitchModelPortSpeeds": ".switch_model_port_speeds",
    "SwitchModelPortSpeedsItem": ".switch_model_port_speeds_item",
    "SwitchPort": ".switch_port",
    "SwitchPortList": ".switch_port_list",
    "SwitchState": ".switch_state",
    "Vehicle": ".vehicle",
    "VehicleBattery": ".vehicle_battery",
    "VehicleBatteryMaterial": ".vehicle_battery_material",
    "VehicleElectricMotor": ".vehicle_electric_motor",
    "VehicleElectricMotorList": ".vehicle_electric_motor_list",
    "VehicleFuelChoiceDieselCase": ".vehicle_fuel_choice_diesel_case",
    "VehicleFuelChoiceGasolineCase": ".vehicle_fuel_choice_gasoline_case",
    "VehicleFuelChoiceOther": ".vehicle_fuel_choice_other",
    "VehicleList": ".vehicle_list",
    "VehiclePowerChoiceElectricCase": ".vehicle_power_choice_electric_case",
    "VehiclePowerChoiceIceCase": ".vehicle_power_choice_ice_case",
    "VehiclePowerChoiceIceCaseEnginePosition": ".vehicle_power_choice_ice_case_engine_position",
    "VehicleUnderCarriage": ".vehicle_under_carriage",
    "VehicleUnderCarriageTractionChoiceTracksCase": ".vehicle_under_carriage_traction_choice_tracks_case",
    "VehicleUnderCarriageTractionChoiceTracksCaseTrackType": ".vehicle_under_carriage_traction_choice_tracks_case_track_type",
    "VehicleUnderCarriageTractionChoiceWheelsCase": ".vehicle_under_carriage_traction_choice_wheels_case",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AdditionalPropertiesUnchTarget",
    "AdditionalPropertyTarget",
    "AdditionalPropertyUnchanged",
    "Cont1A",
    "Cont1ACont2A",
    "Cont1ACont2ALeaf2E",
    "Cont1AList2A",
    "Cont1AList2AList",
    "Cont1AList4",
    "Cont1AList4List",
    "Cont1AList4List4A",
    "Cont1AList4List4AList",
    "Cont1AList5",
    "Cont1AList5List",
    "Cont1BState",
    "Cont1BStateList2B",
    "Cont1BStateList2BList",
    "LeafAtTopLevel",
    "LeafRefOption",
    "LeafRefOptions",
    "List1A",
    "List1AList",
    "Switch",
    "SwitchAttribute",
    "SwitchAttributeList",
    "SwitchList",
    "SwitchModel",
    "SwitchModelAttribute",
    "SwitchModelAttributeList",
    "SwitchModelList",
    "SwitchModelPort",
    "SwitchModelPortList",
    "SwitchModelPortSpeeds",
    "SwitchModelPortSpeedsItem",
    "SwitchPort",
    "SwitchPortList",
    "SwitchState",
    "Vehicle",
    "VehicleBattery",
    "VehicleBatteryMaterial",
    "VehicleElectricMotor",
    "VehicleElectricMotorList",
    "VehicleFuelChoiceDieselCase",
    "VehicleFuelChoiceGasolineCase",
    "VehicleFuelChoiceOther",
    "VehicleList",
    "VehiclePowerChoiceElectricCase",
    "VehiclePowerChoiceIceCase",
    "VehiclePowerChoiceIceCaseEnginePosition",
    "VehicleUnderCarriage",
    "VehicleUnderCarriageTractionChoiceTracksCase",
    "VehicleUnderCarriageTractionChoiceTracksCaseTrackType",
    "VehicleUnderCarriageTractionChoiceWheelsCase",
]
