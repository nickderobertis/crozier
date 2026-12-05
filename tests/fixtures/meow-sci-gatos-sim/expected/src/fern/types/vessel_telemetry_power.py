

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VesselTelemetryPower(UniversalBaseModel):
    prod: typing.Optional[float] = pydantic.Field(default=None)
    """
    Power produced
    """

    cons: typing.Optional[float] = pydantic.Field(default=None)
    """
    Power consumed
    """

    battery: typing.Optional[float] = pydantic.Field(default=None)
    """
    Battery charge fraction 0..1 (omitted when no battery).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
