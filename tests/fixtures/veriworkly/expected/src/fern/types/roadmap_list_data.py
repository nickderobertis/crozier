

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .offset_pagination_meta import OffsetPaginationMeta
from .roadmap_feature import RoadmapFeature


class RoadmapListData(OffsetPaginationMeta):
    items: typing.List[RoadmapFeature]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
