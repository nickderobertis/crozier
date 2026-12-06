

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VesselTelemetryAlt(UniversalBaseModel):
    baro: typing.Optional[float] = pydantic.Field(default=None)
    """
    Barometric altitude
    """

    radar: typing.Optional[float] = pydantic.Field(default=None)
    """
    Radar altitude
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
