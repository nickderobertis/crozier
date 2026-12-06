

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VesselTelemetryVel(UniversalBaseModel):
    orb: typing.Optional[float] = pydantic.Field(default=None)
    """
    Orbital speed
    """

    surf: typing.Optional[float] = pydantic.Field(default=None)
    """
    Surface speed
    """

    inr: typing.Optional[float] = pydantic.Field(default=None)
    """
    Inertial speed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
