

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .cycle import Cycle
from .pagination_meta import PaginationMeta


class PaginatedCycles(PaginationMeta):
    data: typing.Optional[typing.List[Cycle]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
