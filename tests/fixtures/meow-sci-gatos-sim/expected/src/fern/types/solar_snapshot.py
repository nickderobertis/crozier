

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SolarSnapshot(UniversalBaseModel):
    index: int
    produced_w: float
    occluded: bool
    sun_aoa_deg: float
    efficiency: float = pydantic.Field()
    """
    Sun efficiency 0..1.
    """

    has_tracker: bool
    tracker_angle_deg: float
    animation_index: typing.Optional[int] = pydantic.Field(default=None)
    """
    Deploy-animation ordinal
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
