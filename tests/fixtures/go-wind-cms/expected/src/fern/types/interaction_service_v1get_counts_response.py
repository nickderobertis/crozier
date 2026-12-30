

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .interaction_service_v1count_map import InteractionServiceV1CountMap


class InteractionServiceV1GetCountsResponse(UniversalBaseModel):
    """
    target_id → 该目标下各 metric 的计数集合。
     未在 counter 表中记录的 (target, metric) 组合不出现在响应中，前端按 0 兜底。
    """

    counts: typing.Optional[typing.Dict[str, InteractionServiceV1CountMap]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
