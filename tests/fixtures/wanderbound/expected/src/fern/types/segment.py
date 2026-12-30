

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .point import Point
from .segment_kind import SegmentKind


class Segment(UniversalBaseModel):
    uid: int
    aid: str
    start_time: float
    end_time: float
    kind: SegmentKind
    timezone_id: str
    points: typing.List[Point]
    route: typing.Optional[typing.List[typing.List[typing.Any]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
