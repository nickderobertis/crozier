

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .daily_lookup import DailyLookup
from .pagination_meta import PaginationMeta


class PaginatedDailyLookups(PaginationMeta):
    data: typing.Optional[typing.List[DailyLookup]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
