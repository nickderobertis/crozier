

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .imperialpoint_v1imperial_point_bi_rate_per_hour import ImperialpointV1ImperialPointBiRatePerHour
from .imperialpoint_v1point_control import ImperialpointV1PointControl


class ImperialpointV1ImperialPoint(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    bi_rate_per_hour: typing.Optional[ImperialpointV1ImperialPointBiRatePerHour] = None
    tree_id: typing.Optional[str] = None
    control: typing.Optional[ImperialpointV1PointControl] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
