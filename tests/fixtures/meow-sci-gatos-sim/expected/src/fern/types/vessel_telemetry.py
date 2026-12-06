

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vec3array import Vec3Array
from .vessel_telemetry_alt import VesselTelemetryAlt
from .vessel_telemetry_mass import VesselTelemetryMass
from .vessel_telemetry_orbit import VesselTelemetryOrbit
from .vessel_telemetry_power import VesselTelemetryPower
from .vessel_telemetry_vel import VesselTelemetryVel


class VesselTelemetry(UniversalBaseModel):
    """
    The compact, SDK-frozen per-vessel telemetry document. Short keys; vectors/quaternions as
    arrays. Byte-identical across HTTP and MQTT.
    """

    seq: int = pydantic.Field()
    """
    Publish sequence of the snapshot.
    """

    ut: float
    warp: float
    id: str
    sit: str = pydantic.Field()
    """
    Situation string.
    """

    controlled: bool
    controllable: bool = pydantic.Field()
    """
    KSA accepts control commands (vessel has a Control Module). Pre-check before commanding; the controlled vessel is always true.
    """

    parent: typing.Optional[str] = pydantic.Field(default=None)
    """
    Parent body name (omitted when unknown).
    """

    pos_cci: typing.Optional[Vec3Array] = None
    pos_ecl: typing.Optional[Vec3Array] = None
    vel_cci: typing.Optional[Vec3Array] = None
    vel: VesselTelemetryVel
    alt: VesselTelemetryAlt
    mass: VesselTelemetryMass
    att_q: typing.List[float] = pydantic.Field()
    """
    Body→CCI attitude quaternion [x, y, z, w].
    """

    orbit: typing.Optional[VesselTelemetryOrbit] = pydantic.Field(default=None)
    """
    Present only while in orbit.
    """

    power: VesselTelemetryPower

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
