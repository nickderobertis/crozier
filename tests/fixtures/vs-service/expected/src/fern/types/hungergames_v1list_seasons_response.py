

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hungergames_v1season_info import HungergamesV1SeasonInfo


class HungergamesV1ListSeasonsResponse(UniversalBaseModel):
    seasons: typing.Optional[typing.List[HungergamesV1SeasonInfo]] = None
    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cursor for the next page; empty when no more results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
