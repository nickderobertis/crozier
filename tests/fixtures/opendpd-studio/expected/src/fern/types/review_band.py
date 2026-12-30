

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .review_band_role import ReviewBandRole


class ReviewBand(UniversalBaseModel):
    available: bool
    edges_hz: typing.List[typing.Any]
    label: str
    reason: typing.Optional[str] = None
    role: ReviewBandRole

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
