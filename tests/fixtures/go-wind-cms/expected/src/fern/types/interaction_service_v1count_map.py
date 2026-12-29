

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .interaction_service_v1metric_count import InteractionServiceV1MetricCount


class InteractionServiceV1CountMap(UniversalBaseModel):
    """
    单个目标下所有请求 metric 的计数集合。
    """

    counts: typing.Optional[typing.List[InteractionServiceV1MetricCount]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
