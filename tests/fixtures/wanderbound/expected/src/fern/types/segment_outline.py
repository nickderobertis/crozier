

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .segment_kind import SegmentKind


class SegmentOutline(UniversalBaseModel):
    """
    Lightweight segment projection - no points or route.
    """

    start_time: float
    end_time: float
    kind: SegmentKind
    timezone_id: str
    start_coord: typing.List[typing.Any]
    end_coord: typing.List[typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
