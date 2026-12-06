

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Time(UniversalBaseModel):
    """
    The clock projection (`/v1/time`, MQTT `gatos/time`).
    """

    ut: float = pydantic.Field()
    """
    Universal sim time
    """

    warp: float = pydantic.Field()
    """
    Current time-warp factor.
    """

    sim_dt: float = pydantic.Field()
    """
    Sim seconds advanced last tick (0 ⇒ paused).
    """

    warp_speeds: typing.List[float] = pydantic.Field()
    """
    The discrete warp factors the game offers.
    """

    auto_warp_active: bool
    auto_warp_target_ut: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
