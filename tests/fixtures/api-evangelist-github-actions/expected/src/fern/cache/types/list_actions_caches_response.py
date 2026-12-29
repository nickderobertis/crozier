

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.actions_cache_entry import ActionsCacheEntry


class ListActionsCachesResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    actions_caches: typing.Optional[typing.List[ActionsCacheEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
