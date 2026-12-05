

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EngineSnapshot(UniversalBaseModel):
    index: int
    active: bool
    vac_thrust_n: float
    isp_s: float
    throttle_cmd: typing.Optional[float] = None
    propellant_available: typing.Optional[bool] = None
    min_throttle: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
