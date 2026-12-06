



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accessor_health import AccessorHealth
    from .action_key import ActionKey
    from .animation_snapshot import AnimationSnapshot
    from .atmosphere_snapshot import AtmosphereSnapshot
    from .attitude_frame import AttitudeFrame
    from .attitude_mode import AttitudeMode
    from .body_snapshot import BodySnapshot
    from .decoupler_snapshot import DecouplerSnapshot
    from .docking_snapshot import DockingSnapshot
    from .encounter_snapshot import EncounterSnapshot
    from .engine_snapshot import EngineSnapshot
    from .environment_snapshot import EnvironmentSnapshot
    from .error import Error
    from .error_errno import ErrorErrno
    from .generator_snapshot import GeneratorSnapshot
    from .light_snapshot import LightSnapshot
    from .navball_snapshot import NavballSnapshot
    from .ocean_snapshot import OceanSnapshot
    from .orbit_snapshot import OrbitSnapshot
    from .quat import Quat
    from .rcs_snapshot import RcsSnapshot
    from .sim_event import SimEvent
    from .sim_snapshot import SimSnapshot
    from .solar_snapshot import SolarSnapshot
    from .status import Status
    from .system_snapshot import SystemSnapshot
    from .tank_snapshot import TankSnapshot
    from .time import Time
    from .vec3 import Vec3
    from .vec3array import Vec3Array
    from .vessel_snapshot import VesselSnapshot
    from .vessel_telemetry import VesselTelemetry
    from .vessel_telemetry_alt import VesselTelemetryAlt
    from .vessel_telemetry_mass import VesselTelemetryMass
    from .vessel_telemetry_orbit import VesselTelemetryOrbit
    from .vessel_telemetry_power import VesselTelemetryPower
    from .vessel_telemetry_vel import VesselTelemetryVel
_dynamic_imports: typing.Dict[str, str] = {
    "AccessorHealth": ".accessor_health",
    "ActionKey": ".action_key",
    "AnimationSnapshot": ".animation_snapshot",
    "AtmosphereSnapshot": ".atmosphere_snapshot",
    "AttitudeFrame": ".attitude_frame",
    "AttitudeMode": ".attitude_mode",
    "BodySnapshot": ".body_snapshot",
    "DecouplerSnapshot": ".decoupler_snapshot",
    "DockingSnapshot": ".docking_snapshot",
    "EncounterSnapshot": ".encounter_snapshot",
    "EngineSnapshot": ".engine_snapshot",
    "EnvironmentSnapshot": ".environment_snapshot",
    "Error": ".error",
    "ErrorErrno": ".error_errno",
    "GeneratorSnapshot": ".generator_snapshot",
    "LightSnapshot": ".light_snapshot",
    "NavballSnapshot": ".navball_snapshot",
    "OceanSnapshot": ".ocean_snapshot",
    "OrbitSnapshot": ".orbit_snapshot",
    "Quat": ".quat",
    "RcsSnapshot": ".rcs_snapshot",
    "SimEvent": ".sim_event",
    "SimSnapshot": ".sim_snapshot",
    "SolarSnapshot": ".solar_snapshot",
    "Status": ".status",
    "SystemSnapshot": ".system_snapshot",
    "TankSnapshot": ".tank_snapshot",
    "Time": ".time",
    "Vec3": ".vec3",
    "Vec3Array": ".vec3array",
    "VesselSnapshot": ".vessel_snapshot",
    "VesselTelemetry": ".vessel_telemetry",
    "VesselTelemetryAlt": ".vessel_telemetry_alt",
    "VesselTelemetryMass": ".vessel_telemetry_mass",
    "VesselTelemetryOrbit": ".vessel_telemetry_orbit",
    "VesselTelemetryPower": ".vessel_telemetry_power",
    "VesselTelemetryVel": ".vessel_telemetry_vel",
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
    "AccessorHealth",
    "ActionKey",
    "AnimationSnapshot",
    "AtmosphereSnapshot",
    "AttitudeFrame",
    "AttitudeMode",
    "BodySnapshot",
    "DecouplerSnapshot",
    "DockingSnapshot",
    "EncounterSnapshot",
    "EngineSnapshot",
    "EnvironmentSnapshot",
    "Error",
    "ErrorErrno",
    "GeneratorSnapshot",
    "LightSnapshot",
    "NavballSnapshot",
    "OceanSnapshot",
    "OrbitSnapshot",
    "Quat",
    "RcsSnapshot",
    "SimEvent",
    "SimSnapshot",
    "SolarSnapshot",
    "Status",
    "SystemSnapshot",
    "TankSnapshot",
    "Time",
    "Vec3",
    "Vec3Array",
    "VesselSnapshot",
    "VesselTelemetry",
    "VesselTelemetryAlt",
    "VesselTelemetryMass",
    "VesselTelemetryOrbit",
    "VesselTelemetryPower",
    "VesselTelemetryVel",
]
