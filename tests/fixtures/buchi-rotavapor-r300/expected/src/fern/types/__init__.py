



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .auto_dest import AutoDest
    from .bath_info import BathInfo
    from .calibration import Calibration
    from .chiller_info import ChillerInfo
    from .cloud_dest import CloudDest
    from .cloud_dest_mode import CloudDestMode
    from .controller_info import ControllerInfo
    from .controller_info_run_counters import ControllerInfoRunCounters
    from .dry import Dry
    from .error import Error
    from .health import Health
    from .health_leak_tests_item import HealthLeakTestsItem
    from .health_leak_tests_item_results import HealthLeakTestsItemResults
    from .info import Info
    from .manual import Manual
    from .messages import Messages
    from .messages_item import MessagesItem
    from .method import Method
    from .process import Process
    from .process_cooling import ProcessCooling
    from .process_global_status import ProcessGlobalStatus
    from .process_heating import ProcessHeating
    from .process_lift import ProcessLift
    from .process_program import ProcessProgram
    from .process_rotation import ProcessRotation
    from .process_vacuum import ProcessVacuum
    from .program import Program
    from .pump_info import PumpInfo
    from .pump_module_info import PumpModuleInfo
    from .rotavapor_info import RotavaporInfo
    from .settings import Settings
    from .settings_cooling import SettingsCooling
    from .settings_display import SettingsDisplay
    from .settings_display_language import SettingsDisplayLanguage
    from .settings_display_units import SettingsDisplayUnits
    from .settings_display_units_pressure import SettingsDisplayUnitsPressure
    from .settings_display_units_temperature import SettingsDisplayUnitsTemperature
    from .settings_heating import SettingsHeating
    from .settings_lift import SettingsLift
    from .settings_network import SettingsNetwork
    from .settings_program import SettingsProgram
    from .settings_program_eco import SettingsProgramEco
    from .settings_rotation import SettingsRotation
    from .settings_sounds import SettingsSounds
    from .settings_vacuum import SettingsVacuum
    from .solvent import Solvent
    from .sub_component_info import SubComponentInfo
    from .tightness_test import TightnessTest
    from .timer import Timer
    from .vacubox_info import VacuboxInfo
    from .webhook import Webhook
    from .webhook_event import WebhookEvent
    from .webhook_verb import WebhookVerb
_dynamic_imports: typing.Dict[str, str] = {
    "AutoDest": ".auto_dest",
    "BathInfo": ".bath_info",
    "Calibration": ".calibration",
    "ChillerInfo": ".chiller_info",
    "CloudDest": ".cloud_dest",
    "CloudDestMode": ".cloud_dest_mode",
    "ControllerInfo": ".controller_info",
    "ControllerInfoRunCounters": ".controller_info_run_counters",
    "Dry": ".dry",
    "Error": ".error",
    "Health": ".health",
    "HealthLeakTestsItem": ".health_leak_tests_item",
    "HealthLeakTestsItemResults": ".health_leak_tests_item_results",
    "Info": ".info",
    "Manual": ".manual",
    "Messages": ".messages",
    "MessagesItem": ".messages_item",
    "Method": ".method",
    "Process": ".process",
    "ProcessCooling": ".process_cooling",
    "ProcessGlobalStatus": ".process_global_status",
    "ProcessHeating": ".process_heating",
    "ProcessLift": ".process_lift",
    "ProcessProgram": ".process_program",
    "ProcessRotation": ".process_rotation",
    "ProcessVacuum": ".process_vacuum",
    "Program": ".program",
    "PumpInfo": ".pump_info",
    "PumpModuleInfo": ".pump_module_info",
    "RotavaporInfo": ".rotavapor_info",
    "Settings": ".settings",
    "SettingsCooling": ".settings_cooling",
    "SettingsDisplay": ".settings_display",
    "SettingsDisplayLanguage": ".settings_display_language",
    "SettingsDisplayUnits": ".settings_display_units",
    "SettingsDisplayUnitsPressure": ".settings_display_units_pressure",
    "SettingsDisplayUnitsTemperature": ".settings_display_units_temperature",
    "SettingsHeating": ".settings_heating",
    "SettingsLift": ".settings_lift",
    "SettingsNetwork": ".settings_network",
    "SettingsProgram": ".settings_program",
    "SettingsProgramEco": ".settings_program_eco",
    "SettingsRotation": ".settings_rotation",
    "SettingsSounds": ".settings_sounds",
    "SettingsVacuum": ".settings_vacuum",
    "Solvent": ".solvent",
    "SubComponentInfo": ".sub_component_info",
    "TightnessTest": ".tightness_test",
    "Timer": ".timer",
    "VacuboxInfo": ".vacubox_info",
    "Webhook": ".webhook",
    "WebhookEvent": ".webhook_event",
    "WebhookVerb": ".webhook_verb",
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
    "AutoDest",
    "BathInfo",
    "Calibration",
    "ChillerInfo",
    "CloudDest",
    "CloudDestMode",
    "ControllerInfo",
    "ControllerInfoRunCounters",
    "Dry",
    "Error",
    "Health",
    "HealthLeakTestsItem",
    "HealthLeakTestsItemResults",
    "Info",
    "Manual",
    "Messages",
    "MessagesItem",
    "Method",
    "Process",
    "ProcessCooling",
    "ProcessGlobalStatus",
    "ProcessHeating",
    "ProcessLift",
    "ProcessProgram",
    "ProcessRotation",
    "ProcessVacuum",
    "Program",
    "PumpInfo",
    "PumpModuleInfo",
    "RotavaporInfo",
    "Settings",
    "SettingsCooling",
    "SettingsDisplay",
    "SettingsDisplayLanguage",
    "SettingsDisplayUnits",
    "SettingsDisplayUnitsPressure",
    "SettingsDisplayUnitsTemperature",
    "SettingsHeating",
    "SettingsLift",
    "SettingsNetwork",
    "SettingsProgram",
    "SettingsProgramEco",
    "SettingsRotation",
    "SettingsSounds",
    "SettingsVacuum",
    "Solvent",
    "SubComponentInfo",
    "TightnessTest",
    "Timer",
    "VacuboxInfo",
    "Webhook",
    "WebhookEvent",
    "WebhookVerb",
]
