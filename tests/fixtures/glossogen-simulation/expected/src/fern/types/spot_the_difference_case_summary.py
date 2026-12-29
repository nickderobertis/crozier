

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_object import SpotObject
from .spot_planted_difference import SpotPlantedDifference


class SpotTheDifferenceCaseSummary(UniversalBaseModel):
    """
    Per-round case metadata used by the round-detail panel.

    Mirrors the ``SpotTheDifferenceCaseStarted`` event, repackaged as a stable
    DTO so the frontend never has to touch raw event JSON.
    """

    round_number: int
    case_number: int
    grid_size: int
    difference_count: int
    scene_a: typing.List[SpotObject]
    scene_b: typing.List[SpotObject]
    differences: typing.List[SpotPlantedDifference]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
