

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .search_application_session_stats import SearchApplicationSessionStats


class GetSearchApplicationSessionStatsResponse(UniversalBaseModel):
    stats: typing.Optional[typing.List[SearchApplicationSessionStats]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
