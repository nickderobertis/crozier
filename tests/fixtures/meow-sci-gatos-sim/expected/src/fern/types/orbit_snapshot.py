

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OrbitSnapshot(UniversalBaseModel):
    """
    Orbit elements (altitudes above the parent surface, not radii).
    """

    apoapsis_altitude: typing.Optional[float] = None
    periapsis_altitude: typing.Optional[float] = None
    eccentricity: typing.Optional[float] = None
    inclination_deg: typing.Optional[float] = None
    sma_meters: typing.Optional[float] = None
    period_seconds: typing.Optional[float] = None
    lan_deg: typing.Optional[float] = None
    arg_pe_deg: typing.Optional[float] = None
    true_anomaly_deg: typing.Optional[float] = None
    time_to_apoapsis: typing.Optional[float] = None
    time_to_periapsis: typing.Optional[float] = None
    next_patch_event_ut: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
