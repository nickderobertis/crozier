

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gallery_ranking_algorithm import GalleryRankingAlgorithm


class GalleryRanking(UniversalBaseModel):
    algorithm: GalleryRankingAlgorithm
    algorithms: typing.List[str]
    half_life_days: int
    random_share: float
    updated_at: typing.Optional[dt.datetime] = None
    updated_by: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
