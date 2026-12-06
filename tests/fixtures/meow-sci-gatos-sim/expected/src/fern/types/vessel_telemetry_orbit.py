

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VesselTelemetryOrbit(UniversalBaseModel):
    """
    Present only while in orbit.
    """

    ap: typing.Optional[float] = pydantic.Field(default=None)
    """
    Apoapsis altitude
    """

    pe: typing.Optional[float] = pydantic.Field(default=None)
    """
    Periapsis altitude
    """

    ecc: typing.Optional[float] = None
    inc: typing.Optional[float] = pydantic.Field(default=None)
    """
    Inclination
    """

    sma: typing.Optional[float] = pydantic.Field(default=None)
    """
    Semi-major axis
    """

    period: typing.Optional[float] = pydantic.Field(default=None)
    """
    Period
    """

    ta: typing.Optional[float] = pydantic.Field(default=None)
    """
    True anomaly
    """

    t_ap: typing.Optional[float] = pydantic.Field(default=None)
    """
    Time to apoapsis
    """

    t_pe: typing.Optional[float] = pydantic.Field(default=None)
    """
    Time to periapsis
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
