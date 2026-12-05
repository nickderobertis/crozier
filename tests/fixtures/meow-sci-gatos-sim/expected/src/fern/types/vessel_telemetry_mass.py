

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VesselTelemetryMass(UniversalBaseModel):
    t: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total mass
    """

    d: typing.Optional[float] = pydantic.Field(default=None)
    """
    Dry mass
    """

    p: typing.Optional[float] = pydantic.Field(default=None)
    """
    Propellant mass
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
