

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .animation_snapshot import AnimationSnapshot
from .decoupler_snapshot import DecouplerSnapshot
from .docking_snapshot import DockingSnapshot
from .encounter_snapshot import EncounterSnapshot
from .engine_snapshot import EngineSnapshot
from .environment_snapshot import EnvironmentSnapshot
from .generator_snapshot import GeneratorSnapshot
from .light_snapshot import LightSnapshot
from .navball_snapshot import NavballSnapshot
from .orbit_snapshot import OrbitSnapshot
from .quat import Quat
from .rcs_snapshot import RcsSnapshot
from .solar_snapshot import SolarSnapshot
from .tank_snapshot import TankSnapshot
from .vec3 import Vec3


class VesselSnapshot(UniversalBaseModel):
    """
    One vessel's full record. Vectors/quaternions are `{x,y,z[,w]}` objects here.
    """

    id: str
    name: str
    situation: str
    position_cci: typing.Optional[Vec3] = None
    latitude_deg: typing.Optional[float] = None
    longitude_deg: typing.Optional[float] = None
    orbital_speed: typing.Optional[float] = None
    surface_speed: typing.Optional[float] = None
    inertial_speed: typing.Optional[float] = None
    attitude_body2cci: typing_extensions.Annotated[
        typing.Optional[Quat], FieldMetadata(alias="attitude_body2_cci"), pydantic.Field(alias="attitude_body2_cci")
    ] = None
    body_rates_rad_s: typing.Optional[Vec3] = None
    barometric_altitude: typing.Optional[float] = None
    radar_altitude: typing.Optional[float] = None
    mass_total: typing.Optional[float] = None
    mass_dry: typing.Optional[float] = None
    mass_propellant: typing.Optional[float] = None
    orbit: typing.Optional[OrbitSnapshot] = None
    engines: typing.List[EngineSnapshot]
    tanks: typing.List[TankSnapshot]
    battery_charge_fraction: typing.Optional[float] = None
    parent_body_name: typing.Optional[str] = None
    lights_master_on: typing.Optional[bool] = None
    animations: typing.Optional[typing.List[AnimationSnapshot]] = None
    position_ecl: typing.Optional[Vec3] = None
    velocity_cci: typing.Optional[Vec3] = None
    center_of_mass: typing.Optional[Vec3] = None
    controlled: typing.Optional[bool] = None
    controllable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    KSA accepts control commands (Vehicle.IsControllable); gatOS does not gate, relies on KSA's lockout. (4750)
    """

    navball: typing.Optional[NavballSnapshot] = None
    throttle_cmd: typing.Optional[float] = None
    attitude_mode: typing.Optional[str] = None
    attitude_frame: typing.Optional[str] = None
    rcs_on: typing.Optional[bool] = None
    environment: typing.Optional[EnvironmentSnapshot] = None
    power_produced_w: typing.Optional[float] = None
    power_consumed_w: typing.Optional[float] = None
    battery_capacity_joules: typing.Optional[float] = None
    rcs: typing.Optional[typing.List[RcsSnapshot]] = None
    solar: typing.Optional[typing.List[SolarSnapshot]] = None
    generators: typing.Optional[typing.List[GeneratorSnapshot]] = None
    lights: typing.Optional[typing.List[LightSnapshot]] = None
    docking: typing.Optional[typing.List[DockingSnapshot]] = None
    decouplers: typing.Optional[typing.List[DecouplerSnapshot]] = None
    encounters: typing.Optional[typing.List[EncounterSnapshot]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
